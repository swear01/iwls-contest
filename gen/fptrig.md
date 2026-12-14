# fptrig / fptrigira — a bit-exact bf16 sine datapath (ex206)

`gen/fptrig_proto.py` established *what* to compute (fixed-point range reduction + a four-term
Horner chain, 0/65536 against `ref/ex206.py`).  This directory holds the AIG generator that grows
that algorithm into logic, plus the width study that says how narrow every field can get before a
bit flips.

```
python3 gen/fptrig_aig.py                     # build, self-check all 65536 inputs, write the AIG
python3 gen/fptrig_aig.py --variants all      # + the tree/adder variants
python3 gen/fptrig_aig.py --blocks            # per-block AND breakdown
python3 gen/fptrig_aig.py --sweep             # width / order / truncation sensitivity scan
python3 gen/fptrig_aig.py --tune              # re-derive the per-stage drops (~15 min)
```

Seeds registered under `seeds/fptrigira/` (`verify_seed.py … &cec` against `data/truth/ex206.truth`).
Round 2 (`datapath2-*`: per-stage accumulator scales + a log-depth normaliser) replaces round 1
(`datapath-*`, 17,721 @ 288 / 17,943 @ 289 / 19,466 @ 270 / 16,685 @ 521):

| src | AND | lev | note |
|---|---:|---:|---|
| `fptrigira/datapath2-tdm` | **14,895** | 237 | best area |
| `fptrigira/datapath2-balanced` | 15,053 | 237 | default config |
| `fptrigira/datapath2-shallow` | 16,131 | 221 | arrival-time final adders |
| `fptrigira/datapath2-small` | 14,029 | 446 | plain array + ripple: area floor |

Everything below is checked twice: the AIG is simulated against `ref/ex206.py` on all 65,536
inputs (`aiglib.simulate` vs `reference_columns`, no ABC involved), and the integer model inside
`gen/fptrig_aig.py` is checked against the *same* AIG input by input.

## Datapath

```
x[15:0] ─┬─ s = x15
         ├─ e = x[14:7] ──► ROM C[p] (34 bits)     p = e-127
         └─ frac = x[6:0] ─► u = 128+frac (8 bits, u7 = 1)
                                  │
                    Prod = u * C[p]   (columns 0..33 only)
                                  │
                    Y = Prod >> 6     (28 bits, y = m·2/π mod 4)
                     ├─ r  = Y[25]            round bit
                     ├─ q  = (Y[27:26]+r)%4   quadrant
                     └─ |f| = r ? 2^26-Y[25:0] : Y[25:0]        f = y-n, |f| ≤ 2^25
                                  │
                    t = round(|f|²/2^30)      Q22, t ≤ 0.25
                       ┌──────────┴───────────┐
        sin = |f|·(A1 - t·(A3'- t·(A5 - t·(A7'- t·A9))))
        cos =       (B0 - t·(B2'- t·(B4 - t·(B6'- t·B8))))
                       └──────────┬───────────┘
                    mag = q0 ? cos : sin         flip = s ⊕ q1 ⊕ (¬q0 ∧ r)
                                  │
                    rne8: k = bit_length(mag), shift = k-8, barrel shift, round-to-even,
                          exponent = k+103+carry,   word = mant | exp | flip
                                  │
              e==0 → ±0 ;  e==255 → 0x7fc0 ;  e<122 (p<-5) → x
```

Three things make this small compared to a literal transcription of the model:

1. **The π/2 multiply is folded into the coefficients.**  The polynomial is written in
   `f`, the *fraction of a quadrant*, so `sin(πf/2) = f·(a1 + a3t + a5t² + a7t³ + a9t⁴)` with
   `a_k = (π/2)^k`-scaled Taylor coefficients.  The model's second full matrix multiply (`fr·P`,
   ~25×25) disappears completely.
2. **Sign folding.**  The coefficients alternate, so every Horner stage is
   `|A_i| − t·h`: all accumulators stay non-negative, only the final `|f|·h0` carries `f`'s sign
   (one XOR).  The squarer's input is `|f|`.
3. **Per-stage truncation.**  A stage only needs the partial products that can still reach its
   error budget.  Inner stages are attenuated by `t ≤ 0.25` per level, so they can drop many more
   columns and low `t` bits than the outer ones (`m_*` in `CFG`).  Dropping whole pp columns
   throws away their carry — worth up to ~1 LSB of that stage — which is exactly why the drops
   are per stage and verified end to end rather than derived.

Also: the first multiply only needs product columns 0..33 (`u7 = 1` makes the top row free), the
squarer is folded (diagonal once at `2i`, cross terms once at `i+j+1`), the leading-one search is
a 15-mux binary search on the suffix-OR tree, and the barrel shifter produces the round bit and
the sticky in the same five levels.

## Per-block area (default config, 15,444 AIG nodes → 15,053 AND after cone pruning)

| block | AND | depth | what it is |
|---|---:|---:|---|
| ROM | 1,321 | 14 | 34 outputs × 8 exponent bits, ABC `&deepsyn`; 133 live rows, 123 don't cares |
| mult1 | 1,874 | 35 | 8×34 truncated array (272 pp cells, the `u7` row is free) + 34-bit adder |
| absf | 235 | 12 | two's-complement conditional negate of `Y[25:0]` |
| square | 1,314 | 77 | 26×26 folded squarer, pp columns ≥ 27 kept |
| poly | 9,950 | 181 | 8 Horner multiplies at three different accumulator scales |
| round | 623 | 56 | leading-one binary search, 4-level barrel, round-to-even, exponent pack |
| muxes | 127 | | special cases + sin/cos select |
| **total** | **15,444** | 237 | (15,053 AND) |

Per Horner stage (AND, depth at that node): `h3` **0** — the truncation turns it into a constant,
`h2` 92 @ 90, `h1` 712 @ 115, `h0` 1,873 @ 146, `|f|·h0` 2,769 @ 181, `g3` 23 @ 85, `g2` 294 @ 105,
`g1` 1,318 @ 136, `g0` 2,869 @ 168.  The two wide terminal multiplies (`|f|·h0`, `g0`) are 56 % of
the polynomial.

With every drop set to 0 the same generator produces 33,465 AND @ lev 311 (35,427 nodes), i.e.
the per-stage truncation is worth 46 %.  ABC's `fraig` shaves the undropped version to
29,537 @ 305; on the dropped one `&synch2; &deepsyn -T 30` reaches 15,036 @ 415, but that is
deeper than the deepest VBS point (358) so it is not registered.

## Width / order sensitivity (`--sweep`)

Baseline is `gc=32, K=26, sq=30, Q=23`, 5 polynomial terms.  Counts are mismatches out of 65,536.

| knob | value → mismatches |
|---|---|
| ROM fractional bits `gc` (ROM = gc+2 bits) | 28 → 12, 30 → 2, **31 → 0**, 32 → 0, 34 → 0, 36 → 0 |
| kept bits of y / `\|f\|` width `K` | 22 → 588, 23 → 114, 24 → 36, 25 → 16, **26 → 0** |
| polynomial scale `Q` | 20 → 26, 21 → 8, 22 → 6, **23 → 0**, 24 → 0 |
| squarer scale `sq` (`t = \|f\|²/2^sq`, T = 2K−sq) | 28 → 4, 29 → 2, **30 → 0**, 32 → 18, 34 → 34 |
| polynomial terms | 3 → 222, 4 → 6, **5 → 0** |
| extra pp columns dropped in every stage | +2 → 6, +4 → 44, +6 → 124, +8 → 328 |

Readings:

* **`K=26` is the hard wall.**  `f` is a 26-bit signed fraction of a quadrant; each bit removed
  costs mismatches roughly geometrically (16 at K=25 → 36 at 24 → 114 at 23 → 588 at 22).  The
  datapath cannot be narrowed by "just a few bits" — the output rounding needs ~24 significant
  bits of the reduced argument.
* **`Q=22` costs 6 inputs, `Q=23` is clean.**  The failures are tie-adjacency effects: the true
  sine lands within one LSB of a rounding boundary for a handful of the 65,536 inputs.  `0x4ae6`
  (p=22, frac=102) is the canary — it is also the first input to fail when `gc`, `Q` or the
  truncation drops are pushed one step too far.
* **`gc=31` is the minimum for the reduction constant** (32 used, one bit of margin).  Below that
  the per-exponent constant is not exact enough: `u·2^-gc` is an absolute error in y and the
  rotated `r` inherits it, independent of the exponent — so no wide Payne-Hanek ROM helps.
* **5 polynomial terms are required.**  4 terms leave 6 inputs wrong, 3 terms 222.  These are
  plain Taylor coefficients; a minimax fit over t∈[0,0.25] would reach the budget with 4 terms for
  the sine half (max error 4.8e-9) but not for the even half (2.8e-8, one bit short), so no stage
  is removed and nothing is saved.
* **The truncation drops are ~2 columns from the cliff** (+2 everywhere → 6 mismatches), which is
  why they are set by a search (`--tune`, greedy binary search on the model, ~6 min) instead of
  by hand.  `CFG` holds its result.

## Where the area goes, and why < 10,000 was not reached

A partial product costs 1 AND gate; compressing `n` pp over `c` columns costs `n−2c` full adders
at ~7 AND each in AIG (aiglib full adder = two half adders + an OR), so a multiplier is
≈ 8 AND per partial product.  A 26×26 squarer is 351 pp → 2,800 AND; a 21×24 Horner multiply is
~480 pp → 3,200 AND.  Bit-exactness forces ~24-bit fixed-point arithmetic (`K=26, Q=23` above),
which puts a floor of roughly 2,500 pp ≈ 18,000 AND on *any* straight fixed-point datapath for
this function.  Getting to 7,892 (the VBS point, at depth 358) requires the bit-level sharing that
logic synthesis finds and arithmetic cannot: the datapath computes all 24 bits of the value
uniformly, while a rewritten netlist only materialises the bits that the 8-bit rounding can
actually distinguish.

Concretely, the levers that were tried and their measured worth:

| change | effect |
|---|---|
| fold π/2 into the coefficients (no second matrix multiply) | −25 % area, and it is what makes the pipeline fit |
| sign folding (all stages subtract a magnitude) | required for correctness; also lets the squarer take `\|f\|` |
| per-stage pp-column dropping + `t` bit slicing | 33,465 → 17,943 AND (−46 %) |
| squarer pp dropping (columns < 27) | 2,879 → 1,314 |
| **per-stage accumulator scales** (`h3` Q12, `h2` Q15, `h1` Q18; `g3..g1` Q14/Q16/Q20) | poly 12,845 → 9,950, total 17,721 → 15,053 @ 237 (−15 %, and −51 depth) |
| **log-depth suffix-OR** in the normaliser (was a 24-deep serial chain) | lev 289 → 273 |
| ABC `fraig` / `&if` / `&dch` / `&deepsyn` post-passes | 29,537 @ 305 (undropped) / no change / 31,888 @ 303 / 15,036 @ 415 (deeper than every VBS point) |

Three further ideas were analysed in round 2 and rejected with measurements:

* **Quarter-quadrant (π/8) reduction with a 2-bit octant.**  It removes one series term per branch,
  but the terms it removes are the *cheap* ones: at the current truncation `h3` costs **0** AND (it
  collapses to a constant) and `g3` 23, and both sit off the critical path (`h3` depth 0, `g3` 85
  against a chain that reaches 181) — so depth gains nothing either.  Meanwhile the odd octants
  need `(cos r ± sin r)/√2`: either a ×1/√2 constant multiply (≈1.5 k AND) or muxed coefficient
  sets (≈free, but then both chains are still built).  The halved `t` range is worth only a few
  percent of the multiply widths.  Net: no gain, so it was not built.
* **Booth radix-4.**  Implemented and debugged; the blocking detail is that a *negative digit* must
  complement its row bits at **run time** (the digit sign is a literal, and `BitHeap.add`'s `neg`
  flag is a static bool), which costs one XOR per partial-product cell on top of the 2–3 AND digit
  select.  For a 21×24 stage: plain 504 cells + 408 full adders = 3,360 AND; Booth 275 cells × ~5.5
  + 179 full adders = ~2,700 AND — a ~20 % win on the wide multiplies (≈1.4 k total) and one extra
  recoding level of depth, not the ~1.6× I estimated before accounting for the sign handling.  The
  code was removed after it failed self-check rather than shipped half-working.
* **Table + interpolation for the polynomial.**  An 8-input 24-bit table costs ~35 AND per output
  bit (the ROM here is 1,321 AND for 34 outputs), so sin+cos value/slope tables are ≈3.7 k AND and
  the interpolation multiplier still costs ~8 AND per partial product.

Depth: 288 → **237** (log-depth normaliser −16, coarser inner scales −35).  The remaining depth is
almost entirely the serial datapath: ROM 14 → mult1 35 → square 77 → `h2` 90 → `h1` 115 → `h0` 146
→ `|f|·h0` 181 → normaliser 237.  Getting below ~200 needs one fewer multiply on that path (the
π/8 fold is the natural candidate, but it costs area as measured above) or carry-save accumulators
that defer the carries between Horner stages — which changes the per-stage rounding and would have
to be re-validated end to end.

Bottom line: 14,895 @ 237 (`datapath2-tdm`) is 52 % smaller than the previous front point (31,198 @ 29) and 21 %
smaller than round 1 of this datapath (17,721 @ 288), with the depth down from 288 to 237.  It is
still ~1.9× the VBS area (7,892 @ 358) and 8× deeper than the shallow front points, so it buys the
middle/deep VBS depths rather than the whole front.  The 10,000-AND target is still **not** reached:
bit-exact rounding forces ~24-bit fixed-point arithmetic (`K=26`, `Q=23` — see the sweep above), and
a partial product costs ~8 AND in AIG (1 cell + ~7/2 full adders), so ~1.8 k pp cells is the floor
for this algorithm as written.  The measured floor of the class is ~14 k.

## Round 3: filling the mid-depth gap, and the ex226 (fp16) width study

### Mid-depth points (lev 60 / 100 / 150)

The datapath cannot be pushed into that band, and the block depths say why.  The critical path is
ROM 14 → mult1 35 → squarer 77 → `h2` 90 → `h1` 115 → `h0` 146 → `|f|·h0` 181 → normaliser 237:
**eight serial arithmetic blocks at ~20–40 levels each**.  A 24-bit multiply is a heap compression
(≈10–15 levels) plus a prefix adder (≈10–12), so no combination of tree (`tdm`/`dadda`/`wallace`/
`array`) and adder (`ripple`/`sklansky`/`ks`/`bk`/`arrc*`) topologies gets below ~221 — the whole
16-combination sweep spans 221 (tdm+arrc0) to 526 (array+ripple).  ABC cannot restructure arithmetic
dependencies either; the measured battery on `datapath2-tdm`:

| ABC pass | AND | lev |
|---|---:|---:|
| `&dch` (dac19) | **13,703** | **229** |
| `&synch2` | 18,688 | 231 |
| `&synch2; &dch` | 14,906 | 228 |
| `&deepsyn -T 100` | **11,541** | 348 |
| `&if -K 6/8/14 [-D]` | unchanged (it is an FPGA LUT mapper) | 237 |

`datapath3-dch` (13,703 @ 229) and `datapath3-deepsyn` (11,541 @ 348) are registered from those
passes; both are smaller than round 2's 14,895 @ 237, and the deepsyn one still sits inside the VBS
depth range (≤ 358).  Neither is a mid-depth point.

What a lev ≈ 130 point would take: replace the Horner chain with the *two-table Taylor* form
`sin(θ_a+w) = S_a + C_a·w − S_a w²/2`, `cos(θ_a+w) = C_a − S_a·w − C_a w²/2` (the same `S_a, C_a`
pair serves both branches).  With a 9-bit table index the residual is `S_a w⁴/24 < 2^-40`, the
tables are 2 × ~25 outputs of 9-input functions (≈2.3 k AND), and the chain becomes
`Y → tables → C_a·w → add → normaliser` ≈ 35 + 10 + 20 + 8 + 56 = **~130 levels** at an estimated
~11 k AND (the `C_a·w` and `S_a·w` products are 25×18, and the squarer disappears entirely).
That is the cheapest route to the 60–150 band; it needs one new poly block in the generator, not a
new format.

### ex226: measured widths before writing any hardware

`ref/ex226.py` is `float16(float32(sin(x)))` — binary16 in/out with a **binary32 intermediate**, so
the datapath has to round twice (to 24 significant bits, then to 11) rather than straight to 8.
A model of the same datapath (π/2 folded, `K` kept y bits, poly at `Q`, `T` for `t`) swept over all
65,536 inputs against `ref/ex226.py` gives:

| knob | clean value |
|---|---|
| ROM constant fractional bits `gc` | 37 (with K=29), 39 (with K=27); 34 → 36 wrong, 36 → 6 |
| kept y bits `K` | 27–29 (26 → 4 wrong) |
| polynomial scale `Q` | 27–28 (26 → 2 wrong, 25 → 4) |
| squarer scale `sq` (`T = 2K−sq`) | T = 23 |
| polynomial terms | 5 (4 → 22 wrong) |
| identity binade (`p < tiny`) | p ≤ −6 |

So fp16 costs **roughly 6 more bits everywhere** than bf16 (ex206: gc 32, K 26, Q 23, T 22): the
11-bit output plus the fp32 hop need `|f|` to 27 bits and the polynomial to Q27.
Live exponents: only `p ∈ [-14, 15]` (30 values) → the reduction ROM is a 5-bit address (vs the
34×8 table for bf16), so the ROM shrinks while the multiplier grows (`u` is 11 bits, `C` 41 bits).
Estimated ex226 seed: ≈22–26 k AND at lev ≈250 — against the current ex226 front (33.5 k at
lev 21–28, 51.9 k at lev 17), which is where the next round should start.

## ex226 — the fp16 build (round 4)

`python3 gen/fptrig_aig.py --bench ex226 [...]` builds it; `gen/fptrig16_proto.py` is the
fixed-point model it is checked against (0/65536).  Both files are format-parametric now: `FMT` in
`gen/fptrig_aig.py` holds `(sign bit, exponent field, UMSB, BIAS, SIG, NAN)` for ex206 (bf16) and
ex226 (fp16), and the reduction constant is `C_p = (2^(p-ULOG)·2/π) mod 4` with ULOG = log2 of the
multiplier's MSB (7 for bf16, 10 for fp16) — that is the `-ULOG` that makes the mod-4 legal.

What changes versus bf16, measured (not assumed):

| | ex206 (bf16) | ex226 (fp16) |
|---|---|---|
| significand bits / output exponent | 8 / 8 | 11 / 5 |
| `u = UMSB + frac` | 8 bits | 11 bits |
| ROM constant `gc` (+2 integer bits) | 32 (34) | 39 (41) |
| reduced-argument bits `K` | 26 | 27 |
| polynomial scale `Q` | 23 | 27 |
| `t = \|f\|²/2^sq`, `T = 2K−sq` | 30 / 22 | 31 / 23 |
| series terms | 5 | 5 |
| identity binade | p < −5 | p < −6 |
| reduction ROM address | 8 bits (133 live) | 5 bits (30 live) |
| extra logic | — | subnormal flush (biased exp ≤ 0) |

`Q=27` (four bits more than bf16) is where the cost comes from: 11 significant output bits instead
of 8, and the polynomial has to be accurate to ~2^-28 relative.

**The float32 hop does not need to be emulated.**  `ref/ex226.py` computes `float16(float32(sin x))`,
so in principle the value must be rounded to 24 bits and then to 11.  Two measurements settle it:
rounding only once at 11 bits gives **0/65536** (identical to the double-rounded model), and the
closest any of the 65,536 values comes to an fp16 tie is **2^-21.0 ulp** (`x=0x6a64`) while the
binary32 rounding can move a value by at most 2^-24 ulp — a factor of 8 of margin, so the
intermediate rounding provably cannot flip any decision on this domain.  Rounding with 20 bits
instead of 24 already gives 42/65,536 wrong, so the *emulated* hop is 8× more sensitive than the
real one: the single 11-bit rounding (with an exact sticky over all bits of the magnitude) is both
cheaper and correct here.

Subnormal outputs need an explicit flush for fp16 (biased exponent ≤ 0 → ±0).  bf16 never hits it
(`Q+2−BIAS < 1`), fp16 does: the threshold is `k + carry >= Q+2−BIAS = 14`, worth ~40 AND.

### ex226 result

| src | AND | lev | note |
|---|---:|---:|---|
| `fptrigira16/datapath` | 17,611 | 265 | generator output (`--bench ex226`) |
| `fptrigira16/datapath-dch` | **16,161** | **255** | + ABC `&dch` |
| `fptrigira16/datapath-deepsyn` | **14,132** | 419 | + ABC `&deepsyn -T 100` (deep end) |

Per block (18,045 AIG nodes): ROM **197** (the 5-bit exponent address and 30 live rows make the
reduction table nearly free), mult1 **3,075** (11×41 truncated array — this is where fp16 grows),
absf 245, squarer 1,707 (27-bit input), poly 11,903 (8 Horner multiplies at Q27 and inner scales
16/18/20 and 16/16/20), round 795 (11-bit significand, 5-bit exponent, subnormal flush), muxes 123.

Against the current ex226 front (33,550 @ 28 is the smallest point, 51,936 @ 17 the shallowest) the
datapath is **52 % smaller in area** but much deeper, so like ex206 it buys the deep end of the
front rather than the middle.  The 8,000-AND target is not reached; the same arithmetic floor
applies, one width class higher (Q 23→27, so pp counts scale by ≈(27/23)²).

## ex207 — bfloat16 tangent: **not built**, and the reason is area, not depth

`gen/fptrigtan_proto.py` validates the algorithm (0/65536 against `ref/ex207.py`) and the shared
core even builds, but the design was stopped before the divider.  The numbers:

| piece | AND | lev |
|---|---:|---:|
| shared core at tangent's widths (ROM + 8×34 + squarer + both Horner chains + a normaliser it would not need) | **23,385** | 274 |
| + radix-4 carry-save divider (estimate) | ≈3,500 | ≈110 |
| → whole datapath | ≈26–28 k | ≈370–390 |

ex207's VBS is 7,402 @ 334, so even the *core alone* is 3.2× the VBS area, and the finished
datapath would sit at ~380 levels — past the deepest VBS point (334), i.e. it would score zero.
Scoring the hypothetical points directly in the official scorer (the current 34,194 covers every
VBS depth, so the only thing a new point can do is shrink area at the deep end):

| hypothetical point | ex207 score | gain |
|---|---:|---:|
| none (current 34,194 covers 16–334) | 26.92 | — |
| +26,000 @ 334 | 27.06 | +0.14 |
| +28,000 @ 334 | 27.02 | +0.10 |
| +20,000 @ 334 | 27.24 | +0.33 |
| +12,000 @ 334 | 27.73 | +0.82 |

To move ex207 the datapath would have to land at 8–12 k, and it cannot: the core is 23,385 because
tangent's precision requirements are wider than sine's (below).  Hence:

> **Go/no-go rule for "grow the datapath for benchmark X":** build it only if
> `current_best_area / VBS_area >= 2.5` **and** the datapath can be expected inside `1.5 x VBS_area`.
> sine: 31,198/7,892 = 4.0 → built 11,541 = **1.46× VBS** ✓ (score 30.2 → 57.3).
> tangent: 34,194/7,402 = 4.6 but the core alone is 23,385 = **3.2× VBS** ✗ — the ratio looks fine
> while the achievable area is not, which is exactly the trap the rule catches.

### Three measured facts worth keeping (they cost nothing to reuse)

1. **Tangent's poles are harmless.**  max |tan| over all 65,536 inputs is **6.2e3** (`x=0x5cbd`) and
   the result exponent field only spans **1..139** — nothing saturates, so no infinity/saturation
   mux is needed (unlike the naive fear).  The special cases are *identical* to the sine's:
   `e==0 → ±0`, `e==255 → 0x7fc0`, and `p < −5` rounds back to `x` (verified per binade: p=−5 is
   128/128 identity, p=−4 only 57/128).
2. **The quadrant sign is `r ^ q0`, not `r ^ q0 ^ q1`.**  `n mod 4 = 2` maps back to `+tan(r)`
   (tan has period π), so the quadrant's bit 1 does not enter the sign — for sine it does, because
   that bit swaps sin/cos.  Getting this wrong flips every other quadrant and is the first bug the
   model hit.
3. **Precision propagation through the division.**  The quotient's relative error is the *sum* of
   sin's and cos's relative errors, so both cores need ~2^-26 relative — 4× tighter than sine.
   The tie statistics agree: the closest approach to a bf16 rounding boundary is **2^-18.1 ulp =
   2^-26.1 relative** (`x=0x613a`) for tangent, against ~2^-24.5 for sine.  Concretely that means
   `Q` 23→26 (and `gc` 32→38, `K` 26→27) and that the per-stage partial-product truncation has to be
   switched off (`d=6`, ≤0.2 LSB): with the sine's tuned `d <= 3` the model stays at 2 wrong inputs
   (`0x74c8`) no matter how wide `gc`/`DIVB` get.  So the sine's cheap-truncation trick does not
   transfer to any function that divides.

The validated tangent model is kept in `gen/fptrigtan_proto.py`; if a future decomposition avoids
the division (or a much shallower divider appears), it is the reference to check against.
