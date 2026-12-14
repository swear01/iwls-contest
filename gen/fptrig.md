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

Seeds registered under `seeds/fptrigira/` (`verify_seed.py … &cec` against `data/truth/ex206.truth`):

| src | AND | lev | note |
|---|---:|---:|---|
| `fptrigira/datapath-tdm` | **17,721** | 288 | best area that still sits inside the VBS depth range |
| `fptrigira/datapath-balanced` | 17,943 | 289 | default config |
| `fptrigira/datapath-shallow` | 19,466 | 270 | arrival-time final adders |
| `fptrigira/datapath-small` | 16,685 | 521 | plain array + ripple: area floor of this structure |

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

## Per-block area (default config, 18,329 AIG nodes → 17,943 AND after cone pruning)

| block | AND | what it is |
|---|---:|---|
| ROM | 1,321 | 34 outputs × 8 exponent bits, ABC `&deepsyn`; 133 live rows, 123 don't cares |
| mult1 | 1,874 | 8×34 truncated array (272 pp cells, the `u7` row is free) + 34-bit adder |
| absf | 235 | two's-complement conditional negate of `Y[25:0]` |
| square | 1,314 | 26×26 folded squarer, pp columns ≥ 27 kept |
| poly | 12,845 | 8 multiplies: `A9`-stage, `h2`, `h1`, `h0`, `|f|·h0`, `B8`-stage, `g2`, `g1`, `g0` |
| round | 613 | leading-one search, 5-level barrel, round-to-even, exponent pack |
| muxes | 127 | special cases + sin/cos select |
| **total** | **18,329** | (17,943 AND, lev 289) |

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

Concretely, the levers that were tried and their measured worth (all on top of the current
structure):

| change | effect |
|---|---|
| fold π/2 into the coefficients (no second matrix multiply) | −25 % area, and it is what makes the pipeline fit |
| sign folding (all stages subtract a magnitude) | required for correctness; also lets the squarer take `\|f\|` |
| per-stage pp-column dropping + `t` bit slicing | 33,465 → 17,943 AND (−46 %) |
| squarer pp dropping (columns < 27) | 2,879 → 1,314 |
| Booth radix-4 on the Horner multiplies | not implemented; ~1.6× fewer pp rows would land ≈14–15 k |
| table + interpolation instead of the polynomial | estimated worse: an 8-input 24-bit table costs ~35 AND per output bit, and the interpolation multiplier still costs ~8 AND/pp |
| ABC `fraig` / `&if` / `&dch` / `&deepsyn` post-passes | 29,537 @ 305 / no change / 31,888 @ 303 / 15,036 @ 415 |

Bottom line: 17,721 @ 288 is 43 % smaller than the previous best front point (31,198 @ 29) but
more than 10× deeper, so it only improves the score at the deepest VBS points; and the 10,000-AND
target was **not** reached — the measured floor of this class of design is ~15–18 k.  The
remaining idea with real headroom is Booth recoding on the Horner multiplies plus per-stage
accumulator scales (`h3` at Q17, `h2` at Q20 …); `_mp`/`_prod` already take the two scales as
separate arguments, so only the extra tuning is missing.
