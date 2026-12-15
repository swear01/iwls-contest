# fpexp2 — bf16 exp / exp10 without the table+interpolation core

`gen/fpexp2_aig.py` is a new bf16 exp datapath for **ex200** (bf16 exp) and **ex202**
(bf16 exp10).  It replaces the previous `table + linear interpolation + quadratic`
structure (`gen/fpexp_aig.py`, 5,529 AND @ lev 123) with:

```
x -> s,e,frac
P  = (128+frac) * round(log2(c) * 2^NVF)      constant multiply, NAF rows + CSA tree
Y  = P >> (s0 + (ehi - e))                    4/5-level barrel shifter (F + k_abs)
F  = s ? -F_abs : F_abs                       two's-complement fold on Q bits (AND-prefix inc)
h,l = F >> nb, F & (2^nb-1)                   8-bit bucket index + residual
m0, tau = table[h]                            256-entry ROM: base significand + threshold
c1 = (l > tau)                                one nb-bit comparator
m  = m0 + c1                                  field = m mod 128, carry if m = 256
E  = (s ? ~k_abs : k_abs) + 127 + carry        exponent field, 10-bit
out = specials mux (NaN / inf / 0 / 1.0 / normal)
```

The key observation is that after computing `F = frac(x_abs * log2(c))` exactly in
Q fractional bits, the rounded 8-bit significand is a **monotone step function of F**
with 256 thresholds.  With an 8-bit bucket (`A=8`) the value `128*2^F` moves by at most
`128*2*ln2/256 = 0.69` mantissa LSB inside one bucket, so there is **at most one threshold
per bucket**.  The whole `2^F` table + interpolation multiply + quadratic block therefore
collapses to one 256-entry table of `(m0, tau)` (24 bits/entry for ex200, 25 for ex202) plus one comparator.

## Result

| bench | Q | NVF | file | AND | lev | self-check (aiglib.simulate vs ref) | ABC `&cec` |
|---|---:|---:|---|---:|---:|---|---|
| **ex200** | 24 | 25 | `seeds/fpexp2/ex200.aig` | **2,422** | **64** | 0 / 65,536 | equivalent |
| **ex202** | 25 | 24 | `seeds/fpexp2/ex202.aig` | **2,673** | **68** | 0 / 65,536 | equivalent |

`print_stats` numbers above are from ABC after reading the written AIG (cone-pruned; the
builder itself contains 2,478 / 2,732 nodes).  Regenerate with:

```
python3 gen/fpexp2_aig.py --bench ex200 --blocks --out seeds/fpexp2/ex200.aig
python3 gen/fpexp2_aig.py --bench ex202 --blocks --out seeds/fpexp2/ex202.aig
abc -q 'read_truth -xf data/truth/ex200.truth; st; &get; &cec -t seeds/fpexp2/ex200.aig; read_aiger seeds/fpexp2/ex200.aig; print_stats'
```

(`--blocks` also runs the exhaustive `aiglib.simulate` check against `ref/ex200.py` /
`ref/ex202.py`.  Table synthesis calls `abc` with `read_truth; ...; write_aiger` and caches
the result in `seeds/fpexp2/tmp/cache`; only tables derived from the function semantics are
synthesized, never the benchmark truth table.)

## Per-block area and depth

ex200 (Q=24, NVF=25, Cf=48,408,813, P=34 bits):

| block | AND | cum | lev | what |
|---|---:|---:|---:|---|
| dec | 43 | 43 | 9 | `is255`, `frac!=0`, `e<118`, `e>133` comparators |
| mult | 539 | 582 | 20 | `P = (128+frac)*Cf` (NAF rows, `tdm` tree, `sklansky` finishing adder) |
| shift | 363 | 945 | 28 | 4-level barrel shifter `V >> sel`, 32 bits |
| abs | 227 | 1,172 | 37 | `l = -F_lo`, `h = ~F_hi + (lo==0)`, muxes, `k = ~k_abs` |
| tab | 1,041 | 2,213 | 49 | 256×24 table `(m0, tau')`, ABC `&deepsyn -T 40` + `&b` |
| cmp | 114 | 2,327 | 59 | 16-bit balanced `l > tau'` + `m0 + c1` incrementer |
| pack | 101 | 2,428 | 60 | `E0 = k+127` (ripple, early), late `Eo = E0+carry`, flush/ovf flags |
| mux | 50 | 2,478 | 64 | special-value priority muxes (NaN/inf/0/1.0) |

ex202 (Q=25, NVF=24, Cf=55,732,705, P=34 bits, 17 live exponents ⇒ 5-bit shift):

| block | AND | cum | lev |
|---|---:|---:|---:|
| dec | 45 | 45 | 9 |
| mult | 489 | 534 | 20 |
| shift | 451 | 985 | 30 |
| abs | 234 | 1,219 | 39 |
| tab | 1,243 | 2,462 | 49 |
| cmp | 119 | 2,581 | 63 |
| pack | 101 | 2,682 | 64 |
| mux | 50 | 2,732 | 68 |

## Width / precision (validated by exhaustive integer model)

The generator embeds the exact Integer model (`make_tables` + the Verilog-free aiglib
netlist); the same widths were checked with a Python fixed-point model before growing AIGs.

| bench | Q | NVF | note |
|---|---:|---:|---|
| ex200 | 23 | any | 1 mismatch (`x=0x40db`, the 2^-24.2 tie canary) |
| ex200 | **24** | 25 | **0 mismatches**; NVF 23/24 fail on the canary, NVF ≥ 25 pass |
| ex202 | 24 | any | 1 mismatch (`x=0xbc95`) |
| ex202 | **25** | 24 | **0 mismatches** (with binary32 double-rounding rule, below) |

`sh = NVF + 134 - Q - e`; `s0 = NVF + 134 - Q - ehi` (minimum shift) and `sel = ehi - e`.
The constant multiply needs `log2(c)` to NVF fractional bits; for `frac*Cf` the product
is `9+NVF` bits.  The sign fold negates only `F` (Q bits) and uses the identity
`k = ~k_abs` for negative x (no exponent negate carry chain).  `F_abs` is never zero on
the live domain for either bench (log2(e) and log2(10) are irrational), so the `F=0`
corner does not occur.

### ex202 double rounding

`ref/ex202.py` rounds through a binary32 intermediate before bf16.  That changes the result
only when the exact value is within 2^-17 of a bf16 tie (measured: **1 input, `x=0xbc95`**,
exact tie distance 4.36e-6).  Because `A=8` buckets still hold at most one threshold, the
double-rounding rule is encoded by shifting the bucket threshold `tau` by ±2^-17 depending
on the parity of the bucket base (`m0 & 1`): `tau[h]` is built with
`target = m0 + 0.5 ± 2^-17`.  This costs **no extra table bits** — ex202 still uses one
256-entry `(m0, tau)` table, and gives 0/65,536 mismatches.

## Measured variants / rejected directions

1. **Previous table+interp+quad datapath** (`gen/fpexp_aig.py`): 5,561 AND @ lev 125
   (5,404 alt) — rejected: 4.6-5.3× larger than VBS and 55 levels too deep.  Its floor
   analysis (~4,500) was intrinsic to *that* structure: 24-bit interpolation multiply
   (1,718 AND) + 63-bit T/SL/Q2 table (1,722) + quadratic (608).
2. **Table+linear interpolation with cheaper books** (analysis, not built): removing
   SL/Q2 from the table (`SL = T*ln2`, `Q2 = T*ln2^2/2` via constant adders) still leaves
   a truncated ~25×17 interpolating multiply (~190 cells, ~1,200-1,400 AND after AIG) and
   a 128×25 table (~700-1,000 AND), i.e. ≥2,000 AND core; the A=8 threshold table is
   strictly smaller (1,041/1,243 AND) and avoids the multiply's depth.
3. **`A=7` threshold table**: a bucket spans `128*(2^{1/128}-1) ≈ 1.39` mantissa LSB, so a
   bucket can cross two thresholds; needs two `(tau, cmp)` pairs and ~44 bits/entry
   (128×44 = 5,632 bits vs 256×25 = 6,400).  Not built: the saving in table bits is offset
   by a second comparator and the second `m0 + c1 + c2` add; the A=8 table already fits
   the area/depth target and has the simpler single-threshold contract.
4. **Generic Yosys behavioral flow** (`assign P = u*Cf`, `case` table, `-` for negate):
   ex200 2,582 AND @ **lev 91**, ex202 2,806 @ **lev 86** — correct but depth fails.
   Depth came from: ripple/array constant multiply (lev 36), ripple 24-bit subtraction in
   the sign fold, and a ripple comparator.  Replaced by NAF+CSA `arrc`/`sklansky` mult
   (lev 20), AND-prefix incrementers, and a balanced prefix comparator → lev 64/68.
5. **Adder/tree grid on the new front** (ex200, before table script change): tdm/bk 492@23
   (front), tdm/sklansky 539@20, dda/arrc0 727@16, etc.  Chosen: `tdm + sklansky`
   (best area/depth balance: total lev 64 with the `deep40` table; `tdm/bk` gives
   2,422 @ 68 before cone pruning, ~16 AND smaller but 4 levels deeper).
6. **Table synthesis scripts**: ex200 table 1,203@9 (`&b` twice), 1,084@11 (`deepsyn16`),
   1,041@12 (`deepsyn40`), 1,023@16 (`deepsyn60`).  ex202 table: 1,243@10 (`&b` twice) is
   chosen; `deepsyn` on ex202 is *bad* — `T20` gives 1,070@19 and `T40` 1,037@**25**
   (the depth blows past the 70 budget), so ex202 keeps the `&b` script.
7. **Barrel-shifter padding / 5th level**: trimming the barrel to `nout+maxshift` columns
   removes constant-folded tails but the AND count is unchanged (the extra MUXes were
   already folded to ANDs with 0).  ex202's 17th exponent (`e=116`, `sel=16`) costs ~90
   extra AND in the barrel; it cannot be folded into the `e<elo` constant case because
   `e=116` has 2 distinct outputs (`0x3f7f`, `0x3f80`).
8. **Area-oriented ABC `&deepsyn` on our finished seed** (reference only, not kept):
   ex200 2,422@64 → **1,384 @ lev 73**; ex202 2,673@68 → 1,485 @ lev 95.  Adding `&b`
   gives 1,426 @ 72.  So this structure's resynthesized area floor is ~1.4 k AND, about
   **1.3× the VBS 1,055**, but every such point is 2-3 levels deeper than the lev-70
   target.

## Comparison with the VBS (ex200 1,055 @ lev 70; ex202 1,030 @ lev 78)

* Our seed is **2.3× VBS area but 6 levels shallower** (ex200 2,422@64 vs 1,055@70);
  ex202 2,673@68 vs 1,030@78 (10 levels shallower).
* Cost breakdown vs VBS profile: VBS has 419 nodes magnitude-only + 636 sign-dependent
  and only 9 high-fanout "core operand" signals at levels 45-49 (the sign-folded core
  inputs), plus 101 cut signals.  Its circuit is strongly **resynthesized**: no node equals
  a bit of `F`, `y`, or `2^F` (checked by exact-column matching on the live domain; only
  bits 1..8 of `u*log2e` and 6 bits of the integer exponent survive), and output cones are
  nested (`cone(out6) ⊂ cone(out5) ⊂ ... ⊂ cone(out3)`), which is not the shape of any
  hand-written exp datapath.
* The NTHU/CUHK contest presentation (`data/contest/presentations/
  IWLS_2026_Contest_Presentation_Team_NTHU_CUHK.pdf`) confirms the VBS file `ex200_070.aig`
  is from their **AI-assisted flow**: AI-agentic Verilog rewriting → ABC/ABC9/MockTurtle/CULS
  (GPU `rewire`) + evolutionary Pareto search + cross-AIG structural hashing.  The 1,055 @ 70
  point is the endpoint of that pipeline on a rewritten Verilog seed, not a hand-sized
  datapath.
* Why this structure cannot reach 1,055 at lev ≤70: an exact bf16 exp needs 24-25 bits of
  `F` (measured tie distance 2^-24.2 for ex200, 2^-25.8 for ex202).  Producing that `F`
  costs a ≥33-bit constant multiply + variable barrel shift (~900 AND here, ~419 in VBS's
  resynthesized form), and mapping `F` to the rounded 8-bit significand costs ≥~1,000 AND
  as a threshold table (1,041/1,243; including the 256-entry table).  The remaining
  decode/abs/pack/mux is ~500 AND.  Hand-tuning these blocks lands at 2,422-2,673 AND @
  64-68; aggressive ABC resynthesis halves that to ~1,384 but pushes depth to 73, i.e.
  exactly the trade the VBS pipeline made with a much stronger rewriter/evolution loop.
  Getting to ~1,055 @ 70 needs that rewriter/evolution stage (or a longer run of the
  coordinator's GPU stage on this seed), not another hand rewrite of the arithmetic.
