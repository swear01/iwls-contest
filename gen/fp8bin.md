# fp8bin — FP8 two-operand seeds (ex240–ex249)

Generator: `gen/fp8bin.py` (word-level toolkit in `gen/fp8bin_lib.py`, quick scorer `gen/fp8bin_score.py`).
`python3 gen/fp8bin.py --out seeds/fp8bin/<dir>` builds every variant, simulates all 2^16 inputs against
`ref/exNNN.py`, runs the ABC polish recipes and registers raw semantic seeds plus the per-bench Pareto set of
polished ones through `scripts/verify_seed.py`. Registered files are in `seeds/fp8bin/*.aig` (run 1) and
`seeds/fp8bin/r2..r6/`. Each run used a new directory, so files that are already registered are never overwritten.

Formats come from the refs: E4M3FN uses bias 7 and E5M2-like uses bias 15. Both are finite-only, 0x7f is NaN, and every
overflow saturates to 0x7e. Subnormals are handled exactly and rounding is RNE (hypot E5M2 uses ties-low, which is the
same as even in every reachable case).

## Structures (semantic variants)
- **add** (`r`,`p`): swap by 7-bit code compare, align with a log shifter and sticky (3 guard bits; 2 is wrong and
  fails self-check), add/sub, then leading-zero normalize with an exponent **mask**. The mask caps the shift at eA so
  subnormal results need no right shift. RNE follows, and code = ((eA-lz)<<M)+sig with the hidden bit carrying into
  the exponent. `add2_*` computes the exponent difference for both orders in parallel and selects the exponent by
  candidates. `delta_*` computes code = codeA + delta(fa,hA,fb,hB,d,sub) from a 10/12-input LUT derived from the
  function and checked to be exponent-independent, plus an exact close path. That LUT is large, so `delta_*` only
  helps at depth 23–28.
- **mul/div**: the first version prenormalizes the inputs, computes the mantissa product/quotient (array, Dadda, or a
  6/4-input LUT for the quotient bits plus sticky), then a generic round_pack (gradual underflow by right shift, RNE,
  saturation). `md2_*` folds the exponent into one CSA sum `base` and evaluates the normal path (candidates
  base+{0,1,2}) and the underflow path (all M+2 shifts pre-rounded, selected by base==const) in parallel. This
  halved raw depth (70→33). `cd_*` uses a code-domain LUT over (fa,hA,fb,hB). It is correct but the LUTs with
  subnormals are large.
- **fmod** (exact): A<B gives a. Otherwise r = (mA·2^d) mod mBn, where only B is normalized and
  d = eA-eB+lzB. `chain` does d conditional-subtract steps (small, deep). `log`/`abclog` use one 2^(2^j) mod m LUT
  stage per d bit. `log2g/log3g` group 2–3 d bits per stage (depth 30–35 for ex243). For E5M2, `q_*` and `res_*`
  use d=4q+d4 with residues d mod 3 / mod 4 and 2^d periodicity. The exact encode uses the same masked normalize.
- **hypot**: code = max(codeA,codeB) + delta(fa,hA,fb,hB,d mod 4). The LUT has 10/8 inputs and is derived from the
  ref. We checked that it is exponent-independent and that delta=0 for d≥4. `sel_*` is a candidate-select version
  without the swap mux. It is shallower but much larger.
- ABC is used only for (i) small derived LUTs (`abc*`/`*_dch`/`*_bal` variants, collapse+dch on ≤12-input tables)
  and (ii) whole-circuit post-passes, which are named `+dc2`, `+dch`, `+g8`, `+syn8`, `+k10`, `+dchg`
  (the last four are depth-oriented `&if -g`/`&synch2`).

## Results (raw, before GPU)
Columns: best semantic seed (no `+`) by area, then by depth; best polished by area, then by depth; ABC generic best.

| bench | sem small | sem shallow | polished small | polished shallow | ABC generic |
|---|---|---|---|---|---|
| ex240 | 462@79 r | 1049@53 delta_p | 343@62 p+dch | 1761@24 delta_r+syn8 | 8297@30 |
| ex241 | 511@48 md2arr_r | 535@33 md2_p | 327@60 arr_r+dc2 | 423@16 md2_r+syn8 | 2318@19 |
| ex242 | 604@37 md2_r | 1101@36 cdb_r | 361@36 abctab_r+dch | 421@16 md2bdd_p+syn8 | 2807@26 |
| ex243 | 1193@99 abclog_r | 1834@65 log3g | 796@166 chain_p+dch | 2083@30 log3g+dch+syn8 | 5967@23 |
| ex244 | 319@51 abctab_r | 945@31 sel_bal | 249@39 abctab_p+dch | 1003@14 sel_dch+syn8 | 1219@26 |
| ex245 | 465@79 r | 670@53 delta_p | 316@62 r+dch | 858@23 delta_p+dch+syn8 | 2929@24 |
| ex246 | 327@34 cd_r | 336@31 cd_p | 222@29 md2_r+dc2 | 267@15 md2bdd_p+syn8 | 1014@21 |
| ex247 | 343@35 cd_r | 349@34 cd_p | 216@35 tab_p+dch | 293@15 md2_p+syn8 | 1263@19 |
| ex248 | 497@55 q_r | 598@41 res_one | 361@51 abclog_p+dch | 405@17 res_one+dch+g8 | 2128@21 |
| ex249 | 218@48 abctab_r | 404@24 sel_dch | 160@29 tab_r+dch | 339@13 selbin+dch+g8 | 405@20 |

Raw score vs the frozen VBS (`gen/fp8bin_score.py`; ours / ABC generic seeds):
ex240 45/2, ex241 42/4, ex242 45/1, ex243 77/12, ex244 45/5, ex245 24/4, ex246 37/2, ex247 47/6, ex248 36/4,
ex249 43/5.

## What helped / what did not
- Depth is the limiter. VBS fronts are dense at depth 10–30, and word-level chains (ripple or even prefix) are 30–80
  deep. The depth-oriented ABC recipes on a good semantic seed (`+dch+syn8`, `+g8`) gave the biggest jump (score ×2–4).
- Parallel normal/underflow rounding with candidate exponents (`md2`) was the best semantic change for mul/div.
- Large flat LUTs do not pay. The code-domain mul/div LUTs and the add-delta LUT came out 2× bigger, and the hypot
  candidate-select version was 3× bigger. Small (≤8-input) derived LUTs are fine.
- Open: add (ex245 is the weakest at 24) needs a real far/close design with compound-adder rounding. ex243 has no
  point at depth ≤28 (the VBS front jumps from 28 to 63). The hypot LUT don't-cares (about 50%) are filled with 0;
  a DC-aware minimization could shrink them.
