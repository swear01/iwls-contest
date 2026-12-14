# fpexp — a bit-exact bf16 exp datapath (ex200)

`gen/fpexp_proto.py` fixes *what* to compute (integer fixed point, every field a hardware width),
`gen/fpexp_aig.py` grows the same operations into an AIG.  Both are checked by exhaustion:

```
python3 gen/fpexp_proto.py            # 0/65536 vs ref/ex200.py
python3 gen/fpexp_proto.py --dist     # distance-to-tie histogram = the error budget
python3 gen/fpexp_proto.py --sweep    # width / truncation sensitivity
python3 gen/fpexp_aig.py --blocks     # build, self-check all 65536 inputs, per-block AND
python3 gen/fpexp_aig.py --nvf 27 --cut 24   # the registered alt variant
scripts/verify_seed.py ex200 seeds/fpexp/ex200.aig --src fpexp/datapath
```

Registered (by the caller — these files are written but not registered here):
`seeds/fpexp/ex200.aig` → **5,561 AND @ lev 125** and `seeds/fpexp/ex200_alt.aig` → **5,404 AND @ lev 125**; both ABC `&cec` equivalent against `data/truth/ex200.truth`, and
`aiglib.simulate` equals `ref/ex200.py` on all 65,536 inputs with no ABC involved.

## Result, and why it does not enter the front

| point | AND | lev | comment |
|---|---:|---:|---|
| current front (GPU-polished generic seed) | 4,372 | 22 | what we have to beat |
| **`fpexp/datapath`** (`seeds/fpexp/ex200.aig`) | **5,561** | **125** | defaults (`WIDTHS['ex200']`) |
| **`fpexp/datapath-alt`** (`seeds/fpexp/ex200_alt.aig`) | **5,404** | **125** | `--set nvf=27,cut=24` |
| `fpexp/datapath+deepsyn` | 4,893 | 179 | ABC `&deepsyn -T 6` on the finished AIG: area −11 %, depth +45 % |
| `&dch;&if;&mfs` variant | 6,072 | 125 | worse |
| `&synch2;&deepsyn -T 10` variant | 5,232 | 157 | worse |

The VBS front for ex200 ends at **depth 70 (1,055 AND)**; there is no VBS delay above 70.  A
point at lev 123 is therefore *slower than every delay the scorer asks about*, and on top of
that it is dominated on area by the existing 4,372 @ 22.  Scored with the official
`score_iwls2026.py` against the frozen VBS (`pareto_filter` + `per_delay_scores`), one point per
bench plus the existing front point:

| bench | existing point → score | + our datapath class | gain |
|---|---|---|---:|
| ex200 | 4,372 @ 22 → 25.41 | 5,561 @ 125 | **+0.00** |
| ex200 | | 5,200 @ 70 (hypothetical) | +0.00 |
| ex200 | | 4,000 @ 30 (hypothetical) | +1.63 |
| ex200 | | 2,500 @ 30 (hypothetical) | +13.57 |
| ex202 | 4,164 @ 24 → 24.60 | ≈5,500 @ 80 (hypothetical) | **+0.00** |
| ex202 | | 3,500 @ 50 (hypothetical) | +2.50 |
| ex220 | 11,427 @ 29 → 17.40 | 6,500 @ 125 (hypothetical) | +1.50 |
| ex222 | 10,436 @ 32 → 22.33 | 6,500 @ 130 (hypothetical) | +4.30 |
| ex221 | 14,000 @ 30 → 10.06 | 5,000 @ 130 (hypothetical) | +2.52 |

So: correct, exhaustively verified, and **worth nothing on the scoreboard for ex200/ex202** —
a point must be *both* smaller and shallower than the existing one, and a slow point has to be
several times smaller to compensate (5,200 @ 70 is still worth 0 because the frozen VBS only asks
about delays ≤ 70 and 4,372 < 5,200).  The fp16 benches are the only place where a deep datapath
buys anything at all (+1.5 … +4.3), because their VBS delays run out to 203 and 297.

That is the measured answer for ex200, and it is not a tuning accident — the two sections below
are why (the arithmetic needs 24 significand bits, and 24-bit arithmetic needs 3 chained
multiply-sized blocks, each ~1.5 k AND and ~20 levels).

## The precision budget (measured, not assumed)

`--dist` walks the 4,096 live inputs (2 signs × 16 binades × 128 fractions) and measures how
close the exact significand `mantissa*256` comes to a rounding tie:

| distance to tie (mantissa LSBs) | inputs |
|---|---:|
| < 1e-5 | 0 |
| < 3e-5 | 2 |
| < 1e-4 | 2 |
| < 3e-4 | 5 |
| < 1e-3 | 12 |
| < 3e-3 | 31 |
| < 1e-2 | 95 |

The minimum is **1.196e-5** at `x=0x40db` (p=2, frac=91, significand 234.5000119…), which is
**2^-24.2 relative** — so the significand has to be good to ~24 bits and the *reduced argument* `f`
to 2^-23.7 absolute.  Every width below is a consequence of that one number, and `x=0x40db` is
the canary for every truncation knob: it is the first (and usually only) input that breaks.

The live range itself is tiny: `e <= 117` (|x| < 2^-9) gives 0x3f80 on both signs and `e >= 134`
(|x| >= 128) gives 0 (+inf / 0 for negative), so only `e in [118,133]` — **16 binades** — ever
reach the datapath.  There are 2,068 distinct output words.

## Datapath

```
x -> s, e, frac;  p = e-127;  u = 128+frac
V  = u*log2e                  Q(nvf)   constant multiply, signed-digit rows: no AND cells
Y  = (V >> (nvf+1-QY)) >> t   Q(QY)    t = 6-e[3:0], 4-level barrel shifter, y = |x|*log2e
k,F = divmod(Y, 2**QY);  s=1 -> k = ~k, F = -F   (one adder + 25 muxes)
S  = T[i] + (SL[i]*lo >> QY) + (Q2[i]*lo[cq:]^2 >> qsh)     i = top A bits of F, lo the rest
m8 = (S + 2**(QS-8)) >> (QS-7)                              eight significant bits
word = (k+127 + (m8>>7))<<7 | (m8&127),  0 if k+127 <= 0,  0x7f80 if the exponent >= 255
```

| block | AND | lev | what |
|---|---:|---:|---|
| dec | 52 | 10 | live comparator (118..133), NaN/inf, exponent compares |
| mult1 | 528 | 23 | `V = u*log2e`: 11 signed-digit rows of `frac` + a constant row, then one adder |
| shift | 372 | 31 | 34-bit 4-level barrel shifter for `t = 6-e[3:0]` |
| abs | 210 | 42 | sign fold: `-F` (25-bit two's complement) + `~k`, muxed by the sign |
| tab | 1,722 | 52 | T / SL / Q2 tables on the top 7 fraction bits, one ABC `&deepsyn` call (sharing the index decode) |
| interp | 1,718 | 88 | `SL[i]*lo >> QY`: truncated 18×27 partial-product heap (columns ≥ 23) |
| quad | 608 | 88 | `Q2[i]*lo[8:]^2`: folded 8×8 squarer + a truncated multiply |
| sumS | 361 | 102 | `T + term + quad`, `m8` rounding constant folded in (28-bit adder) |
| round | 0 | 102 | bf16 never ties, so half-up is folded into the heap (fp16 uses RNE: 86-229) |
| pack | 114 | 116 | exponent add, flush / clamp |
| mux | 118 | 125 | specials (NaN, ±inf, 1.0, 0) |
| **total** | **5,806** | **125** | 5,561 AND after cone pruning |

Cost laws that came out of the measurements (they are why the floor is where it is):

* A **constant** multiply is free of AND cells — the rows are just shifts of the input — so
  `V = u*log2e` costs only its adder tree (528).  This is 2.4× cheaper than a per-binade constant
  ROM + a 7×33 array multiplier (95 + 1,255 = 1,350) and also cheaper than shifting `u` by `p`.
* A **truncated** multiply costs ~5.6 AND per partial-product cell (1 cell + ~0.65 full adders,
  a full adder being 7 AND in AIG).  The interpolation needs the *top* of the product only, but
  the carry out of the dropped columns is real: dropping columns below `cut` biases `S` down by
  up to (#dropped cells) LSBs, which is what sets `cut >= 23`.
* A table of `2**a` entries costs ~5.5 AND per entry-output-bit (measured with ABC `&deepsyn`):
  `a=6` 362, `a=7` 695, `a=8` 1,441, `a=9` 2,776, `a=10` 5,845 for a 19-bit table.  The table is
  the *cheapest* block per bit of address, which is why A=7 and an interpolating multiply win
  over A=10 with no multiply.

## Width / truncation scan (`--sweep`, plus AIG runs)

Baseline `QY=25, nvf=31, A=7, QS=26, cq=8, cut=23`.  Mismatches out of 65,536:

| knob | value → mismatches |
|---|---|
| reduced-argument width `QY` | 20 → 1, 22 → 1, **24/25/26 → 0** |
| `log2e` constant `nvf` | 26 → 1, **27..31 → 0** |
| 2^f index `A` | 5 → 3, 6 → 1 (needs the cubic term, see below), **7/8 → 0** |
| significand scale `QS` | 23 → 2, 24 → 2, 25 → 1, **26 → 0** |
| residual bits into the quadratic `cq` | 4 → 3, 5/6/7 → 2, **8 → 0** |
| lowest kept pp column `cut` | ≤ 23 → **0**, 24 → 1 (`0x40db`), 25 → 1, 26 → 2 |
| SL table low bits `slbits` | 18/19/20 → 1, **21 → 0** |
| low bits of `lo^2` dropped `l2drop` | **≤ 8 → 0**, 10 → 1 |
| `V` low bits dropped | 1..4 → 0 (unused, kept 0) |

## Directions measured and rejected

1. **Per-binade constant ROM + array multiplier.**  The ROM is almost free (95 AND for 14 rows ×
   33 bits — ABC sees that the rows are shifts of each other) but the `frac × C[p]` array is
   231 cells ≈ 1,255 AND.  The signed-digit + barrel-shifter form (`mult1`+`shift` = 900 AND,
   lev +8) is 450 AND cheaper.  Built, measured, dropped.
2. **A=6 (half the table area: 785 vs 1,722 in one ABC call).**  Rejected on measurement: with
   `r < 2^-6` the neglected cubic term `(ln2 r)^3/6` is 2.1e-7 ≈ 2.7e-5 mantissa LSBs, twice the
   1.196e-5 budget, and `x=0x40db` fails for every `QY`/`cq` (1 mismatch, all configs).  Adding
   the cubic (a Q3 table + `lo^2*lo`) costs ~250 AND and the heap grows because `nb = QY-A` gains
   a bit (+22 cells ≈ +170), so the net is only ~−270 AND — not worth the extra block.
3. **Merging the interpolation into the T table (a table with no multiply).**  Needs a 2^24-entry
   table; the measured cost curve (5,845 AND already at `a=10`) puts it out of reach.
4. **A monolithic ABC table over the live domain.**  Measured: 4,236 AND @ lev 16 for the 11-bit
   `(p,frac)` table *of one sign*.  The sign is not a sign flip here (`exp(-x) = 2^{1-f}` on the
   negative side), so a table needs 12 address bits and doubles; the datapath shares T/SL between
   the signs for 210 AND.  Also measured: the exponent field alone is only 664 AND while the
   mantissa alone is 3,425 (and its low 4 bits 2,354) — the cost is the mantissa precision, in
   any style of implementation.
5. **Cheaper ABC post-passes.**  `&deepsyn -T 6` on the finished AIG: 5,529 → 4,893 but lev
   123 → 179.  `&dch;&if -K 6;&mfs`, `&synch2;&deepsyn -T 10`: 6,072 / 5,232.  None is a win
   because the depth is already the binding constraint.
6. **Deeper pp-column truncation, narrower sign fold, ripple/prefix adder choices** (`--tree`,
   `--adder`): the depth moves between 114 and 125 and the area between 6,034 and 7,131 for all
   nine combinations — the chain `mult1 → shift → table → interp → sum` dominates, not the
   adders.

## What this says about the remaining five benches

* The structure ports directly: `ex202` (exp10) only changes the constant (`log2e` →
  `log2(10) = 3.32…`), the live range (`|x| < 39`) and the specials (it rounds through binary32,
  so its model needs the double-rounding step); `ex220`/`ex222` (fp16) change the mantissa width
  (10 bits → the significand needs ~3 more bits, so `QY`, `nvf`, `QS` all grow ~3 and the area
  with them), and `ex201`/`ex221` (exp2) are strictly easier — `y = x`, so `mult1` and `shift`
  collapse into a pure shifter (the constant is 1.0).
* The score picture is different for fp16: the ex220 front has VBS delays out to **203** and
  ex222 to **297**, so a deep point does reach six (ex220) / thirteen (ex222) VBS delays.  That is
  the +1.5 / +4.3 in the table above — real, but an order of magnitude below what the same effort
  buys anywhere else in the contest, and it needs ~3 more mantissa bits (10-bit fraction), so
  the real area will be 6,000-7,000 rather than the 5,529 measured here.
* The real lever for these six benches is still the GPU stage (`resyn2rs`/`polish` with a depth
  cap): it took a generic 9,352-AND seed to 4,372 @ 22 for ex200, i.e. it buys both area and
  depth in a way a hand-written datapath cannot.

---

# Port to fp16: ex220 / ex221 / ex222

Same datapath, `Fmt(5, 10, 15)` instead of `Fmt(8, 7, 127)`: `u = 1024+frac`, the significand is
11 bits, the bias is 15, `word = (E<<10) | mant`, and the reference's flush rule is *post*-carry
(`bits < 0x400`) instead of bf16's *pre*-carry (`biased <= 0`).  `gen/fpexp_proto.py --bench`
carries the per-bench semantics; `gen/fpexp_aig.py --bench` grows it.

```
python3 gen/fpexp_proto.py --bench ex220 --dist     # tie-distance budget
python3 gen/fpexp_proto.py --bench ex220 --sweep     # width scan
python3 gen/fpexp_aig.py --bench ex220 --blocks      # build + 0/65536 self-check
abc -q 'read_truth -xf data/truth/ex220.truth; st; &get; &cec -t seeds/fpexp/ex220.aig; read_aiger seeds/fpexp/ex220.aig; print_stats'
```

| bench | func | AND | lev | self-check | `&cec` | score now → +seed |
|---|---|---:|---:|---|---|---|
| ex220 | fp16 exp | **6,829** | 148 | 0/65536 | equivalent | 17.40 → **18.38** (+0.98) |
| ex221 | fp16 exp2 | **5,538** | 120 | 0/65536 | equivalent | 10.06 → **12.19** (+2.13) |
| ex222 | fp16 exp10 | **10,052** | 154 | 0/65536 | equivalent | 22.33 → **22.51** (+0.19) |
| ex200 | bf16 exp | 5,561 | 125 | 0/65536 | equivalent | 25.41 → 25.41 (+0.00) |

Score = official `score_iwls2026.py` (`pareto_filter` + `per_delay_scores`) against the frozen
VBS, current front point plus the new seed, per bench.  **Total +3.3 across these four benches
(+0.03 on the 100-bench mean)** — real, verified, and negligible.  The reason is the same one
that killed ex200: a deep point only reaches the VBS delays that are deeper than itself, and the
frozen VBS at those delays is 2,200-2,500 AND, so a 5-10 k AND point scores 20-30 there no
matter what.

## What changed relative to the bf16 design

| knob | ex200 | ex220 | ex221 | ex222 | why |
|---|---|---|---|---|---|
| `e` live range | 118-133 | 3-18 | 3-18 | 1-17 | measured per bench (16-17 binades; outside is 1.0 or 0/inf) |
| `QY` (reduced-argument bits) | 25 | 27 | 27 | 30 | from `--dist` |
| `QS` (`2^f` scale) | 26 | 28 | 28 | 31 | from `--sweep` |
| `nvf` (`log2e` constant) | 31 | 32 | **20** | 36 | exp2: `logc = 1`, so `V` is a pure shift |
| `A` (table index bits) | 7 | 7 | 7 | **8** | see below |
| `cq` (quadratic residual bits) | 8 | 10 | 10 | 12 | the quadratic term is 2^-12.5 of the significand, so it needs ~2·A-2 bits |
| rounding | half-up | **RNE via binary32** | **RNE via binary32** | **RNE** | see below |
| mult1 / interp / quad / tab (AND) | 528/1718/608/1722 | 889/1927/917/2043 | 0/1615/944/2043 | 976/2639/1201/4137 |

Three things had to be added:

1. **Round-to-nearest-even.**  fp16 does hit exact ties (e.g. ex221 `x=0x11c5`, where the binary32
   intermediate lands exactly on `1+2^-11`), so half-up was worth 1 mismatch per bench.
   `rne(v, k) = (v + 2^(k-1) - 1 + ((v>>k)&1)) >> k` costs a sticky tree + an incrementer
   (`round` block, 86-229 AND).
2. **The binary32 intermediate of `ref/ex220.py` and `ref/ex221.py`.**  Measured: it changes the
   fp16 result on exactly **2 inputs (ex220) and 1 input (ex221)** — and those inputs are canaries,
   because the two roundings disagree only when the exact value is within 2^-24 relative of an
   fp16 tie.  `--dbl` models it as `rne(rne(S, QS-23), 23-M)` (two rounding stages).
3. **`f = 1.0` exactly.**  For exp2, `y = x`, so every integer `y` gives `F = 0` after the sign
   fold, and the QY field wraps to `f = 0` instead of `f = 1` (the result would be half).  A
   `fzero = s & (F == 0)` term folds into the exponent carry.  bf16 exp never hits it.

## Measured budgets (per bench, `--dist`, saturating outputs excluded)

| bench | live inputs | min |sig − tie| | relative | bits |
|---|---|---:|---:|---:|
| ex200 | 4,096 | 1.196e-5 (x=0x40db) | 5.1e-8 | 24.2 |
| ex220 | 29,287 | 5.776e-5 (x=0xa954) | 5.6e-8 | 24.1 |
| ex221 | 30,465 | 1.383e-5 (x=0x11c5) | 6.8e-9 | 27.2 |
| ex222 | 30,984 | 3.510e-6 (x=0x9ba2) | 1.7e-9 | 29.1 |

So fp16 exp is *not* uniformly "bf16 + 3 bits": exp is the same 24 bits, exp2 two more, exp10
**five** more (because `log2(10) = 3.32` magnifies the argument, so the significand of
`10^x` moves 3.3× faster per input step and lands nearer ties).

**ex222 needs `A=8` and that is what costs it the seed.**  With `A=7` the neglected cubic term
`(ln2·r)^3/6` at `r < 2^-7` is 2.6e-8 relative = 2^-25.2, which is 3.9 bits above ex222's 2^-29.1
budget (measured: `x=0x86f3` and `x=0x9972` fail at every `cq`/`QY`/`QS`).  Doubling the table
(`tab` 4,137 AND instead of 2,043) fixes it by shrinking `r`; adding the cubic term instead would
cost ~250 AND and save ~2,000, i.e. ex222 would land near 8,000 and score ~+1.6 instead of +0.19.
That is the one unbuilt optimisation left on this line.

# Is a shallow-and-small bf16 exp possible? (paper assessment, nothing built)

Target shape: **≤ 70 levels, ~1,000-2,000 AND**.  Our datapath is 5,529 @ 123; the existing front
is 4,372 @ 22; the VBS is 1,055 @ 70.  Answer up front: **the depth target is reachable, the area
target is not, and the measured floor (~3,600-4,000 AND) is still 3.5-4× the VBS.**

## Depth 123 → 70

The chain and what each link costs today (lev deltas from `--blocks`):

| link | now | floor with depth-oriented structures | how |
|---|---:|---:|---|
| mult1 | +23 | ~14 | Wallace CSA tree (4 levels) + a Kogge-Stone/Sklansky adder (6) instead of tdm+bk |
| shift | +8 | 8 | 4 levels of 2:1 mux = 8 AIG levels; irreducible |
| tab | +21 | ~12 | ABC `&deepsyn` is area-optimal; a 7-level mux tree is 14, a 2:1-LUT cascade ~10-12 (but see area below) |
| interp | +36 | ~16 | the heap is 20 tall columns compressed by tdm (serial per column); a Wallace tree is ~4 CSA levels + a 6-level adder |
| sumS | +14 | ~6 | Brent-Kung → Sklansky/Kogge-Stone |
| round+pack+mux | +21 | ~10 | parallel prefix compares instead of serial `ge_const`, and one fewer mux level |

Sum of the floors: **≈ 66 levels**.  So ≤ 70 is achievable — but every one of those substitutions
costs area (a prefix adder is ~1.2-1.4× a Brent-Kung one here, and the mux-tree ROM is ~4× the
`&deepsyn` one), so the 70-level version is *bigger* than 5,529, not smaller.

## Area 5,529 → 2,000

Where the 5,529 sits and what the measured floor of each block is:

| block | now | measured floor | why the floor |
|---|---:|---:|---|
| tab (T+SL+Q2, one ABC call) | 1,722 | ~1,700 | 0.21 AND per entry-output-bit (measured: a=6 362, a=7 695, a=8 1,441, a=9 2,776 for a 19-bit table); 63 outputs × 128 entries is 8k bits, and the table's low bits are pseudo-random (the low 4 mantissa bits alone are 2,354 AND as a plain ABC table) |
| interp (truncated 20×27 pp) | 1,718 | ~1,260 | 225 kept cells × 5.6 AND/cell (1 cell + ~0.65 full adder, FA = 7 AND).  The cells cannot be dropped further: the carry out of the dropped columns is up to (#dropped cells) LSBs, which is why `cut=24` fails on `x=0x40db` |
| quad (12×12 squarer + multiply) | 608 | ~450 | needed: at `A=7` the quadratic is 2^-12.5 of the significand, i.e. 17 bits of the answer |
| mult1 (V = u·log2e) | 528 | ~400 | signed-digit rows cost no AND cells; the 41-bit adder is the cost |
| shift | 372 | ~270 | 34 outputs × 4 levels × 2 AND |
| abs / sumS / round / pack / mux / dec | 581 | ~400 | two's complement + one 28-bit adder + muxes |

Sum of floors: **≈ 4,500** for the exact-same algorithm, and the only way below that is to delete
a block, not to narrow one:

* **Drop `quad` (608)** requires `A ≥ 12` (the quadratic is then below the budget) → the table
  becomes 4,096 entries ≈ 8-10 k AND.  Net loss.
* **Drop `interp` (1,718)** requires a table on the full 26-bit reduced argument → impossible.
* **Replace tab+interp+quad by a two-table bipartite sum + carry-save** (the form the brief asks
  about): for 24-bit accuracy the classical split needs two tables of ~2^11 entries.  At the
  measured 0.21-0.29 AND per entry-output-bit that is 2048×26×0.29 ≈ **15 k AND for one table**,
  i.e. 25-30 k for the pair.  *Rejected on measurement* — the table cost law (it doubles per
  address bit) is exactly why the interpolating multiply exists.  What the bipartite form *would*
  buy is depth: two ROMs in parallel + a CSA merge is ~22 levels instead of tab(21)+interp(36) =
  57, so a ~65-70-level version at ~5-6 k AND is plausible.  Small and shallow at the same time:
  no.
* **Narrow the whole datapath** (the "accept mismatches, patch them" route): dropping to
  `QY=20, QS=21, A=6` puts ~30-50 inputs within the tie distance (measured distribution: 12
  inputs below 1e-3, 31 below 3e-3) and saves ~1.5-2 k, but each patch costs ~20-30 AND (a
  16-literal match + a word mux) → ~1 k back, and the result is 1-2 structural changes away from
  being wrong.

## Verdict

**bf16 exp with ≤70 levels and ~1,000-2,000 AND does not exist in this design space.**  The
24-significand-bit requirement (measured: 2^-24.2, set by `x=0x40db`) forces one table pair
(~1.7 k AND) *and* one interpolating multiply (~1.3 k AND) *and* a quadratic correction
(~0.5 k AND); with the `y` path and the pack that is ~4.5 k AND, ≥90 levels unless every adder is
swapped for a deeper-but-fatter prefix tree, which lands ~66 levels at ~5.5-6 k AND.  The VBS's
1,055 @ 70 is 5× below that, so it cannot be a datapath of this shape at all — consistent with
the measured structure profile (VBS sharing 7.18, no decoder front end; ours 1.63 with a 381-node
third level).  The only remaining lever with a measurable payoff is the *GPU stage*, which turned
a 9,352-AND generic seed into 4,372 @ 22 for ex200.
