# Round six seed generators

Run from the repository root with Python 3 and ABC on PATH. Each row is one
smoke test. The scripts accept additional architectures documented in their
module headers. The table lists the designs explored, including controls.

```sh
mkdir -p run/seed6
```

| Benchmarks | Structures compared | Example command |
|---|---|---|
| 200–202, 220–222 | Exponent banks, parallel sign banks, high-fraction partition | `python3 gen/seed6/exp.py ex201 hiseg --out run/seed6/ex201.aig` |
| 203–205, 223–225 | Separate exponent and fraction contributions, log2 followed by a constant multiplier, parallel output-scale banks | `python3 gen/seed6/log.py ex205 --Q 19 --small fx --tab mux --out run/seed6/ex205.aig` |
| 206–207, 226–227 | Fused exponent correction, parallel normalisation, range-reduction product tables | `python3 gen/seed6/trig.py ex207 --fuse --lzc onehot --out run/seed6/ex207.aig` |
| 208–210, 228–230 | Segment residuals, linear interpolation, shared sigmoid sign paths | `python3 gen/seed6/hyper.py ex209 res2 --out run/seed6/ex209.aig` |
| 211–215, 231–235 | Threshold decoding, linear interpolation, integer division or square root | `python3 gen/seed6/pow2.py --out run/seed6 ex211 --arch pwl3s0` |
| 216–219, 236–239 | Parallel residue classes, interval differences, sparse correction | `python3 gen/seed6/pow3.py ex216 rpar ser run/seed6` |
| 240, 244, 245, 249 | Code differences, close/far split, exponent candidates | `python3 gen/seed6/fp8.py ex245 run/seed6/ex245.aig --split fc` |
| 241–243, 246–248 | Effective exponents, direct code tables, remainder decomposition | `python3 gen/seed6/fpmd.py run/seed6 ex246` |
| 250–254 | Two partial values encoded by rank, factorisation, symmetry or segments | `python3 gen/seed6/dot.py ex253 bin-flat run/seed6/ex253.aig` |
| 255–264 | Carry expansion and output-cone selection | `python3 gen/seed6/mul.py ex258 dadda depth or 0 run/seed6/ex258.aig` |
| 265–269 | Flash quotient digits, high/low split, cofactors, reciprocal correction | `python3 gen/seed6/div.py run/seed6 4 flashK2 hilo2 cofA recipc` |
| 270–274 | Folded squarer, split products, carry-save and symmetric decompositions | `python3 gen/seed6/sq.py --out run/seed6 --benches ex270` |
| 275–279 | Threshold and range trees, leading-bit correction, high/low split | `python3 gen/seed6/sqrt.py 8 msbcorr a2 run/seed6/ex275.aig` |
| 280–284 | GF(2) quadratic forms, shared prefix segments, Shannon cofactors | `python3 gen/seed6/prefix.py --bench ex280 --only dk_mux_x --out run/seed6` |
| 285–289 | Direct switches, factored pair weights and control cofactors | `python3 gen/butterfly_control.py ex285 ex286 ex287 ex288 ex289 --mask 8 10 --out run/seed6` |
| 290–294 | Barrel, partial decoders, early XOR and mixed routing | `ARCHS=mixed python3 gen/seed6/rot.py run/seed6 ex290` |
| 295–299 | Majority unroll, encoded pair state, initial-state cofactors | `python3 gen/seed6/ca.py ex295 majunroll run/seed6/ex295.aig` |

For the extra base-2 design, use `python3 gen/seed6/log2_bank.py ex204 --out run/seed6/ex204.aig`.
For an output-level search from verified files in a local snapshot, run
`python3 gen/cone_portfolio.py ladder/FRONTS.tsv --bench ex258 --out run/seed6/mix`.
This last command needs the source AIGs referenced by the TSV, which are stored
outside Git. It searches integer caps by default. Pass `--targets FILE` to restrict
the search to a TSV with `bench` and `L` columns.

The scripts reproduce initial structures. The [recorded front](../../ladder/seed6/README.md)
also includes ABC rewrites, GPU trials and combinations of earlier results.
Recheck every generated file with the original truth table before treating it as
a candidate. For example, from a checkout with the contest data installed, run

```sh
abc -q 'read_truth -xf data/truth/ex207.truth; st; &get; &cec -t run/seed6/ex207.aig; read_aiger run/seed6/ex207.aig; print_stats'
```

Require ABC to report equivalence and use its AND and level counts. Generation
alone does not register a point.
