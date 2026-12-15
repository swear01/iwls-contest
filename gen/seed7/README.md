# Round seven generators

Run from the repository root with Python 3, ABC, and Yosys for the dot/FMA
generator. Use an empty output directory for each search. The table lists
the architectural choices tested on 21 benchmarks. Parameters and optional
post-processing are documented in the individual modules.

| Benchmarks | Designs |
|---|---|
| 203, 205, 223, 225 | Predict the output exponent and use a shared shifted ROM, parallel binade banks or bipartite tables with correction |
| 208, 210, 228, 230 | Use identity or quantised linear regions near zero, exponential or Mitchell predictors elsewhere, then correct the residual |
| 240, 245, 248 | Evaluate both input orders or swap first, select precomputed sums, compute modular exponent residues or subtract exponents |
| 250, 254 | Two's complement, parallel signed magnitudes or early lead prediction, each paired with a normaliser or speculative rounding windows |
| 280–284 | Compose affine prefix states or precompute for four block-entry states |
| 295, 297, 299 | Collapse several rounds into a window, build overlapping majority networks or carry the mixed vector across round boundaries |

## One example per group

```sh
mkdir -p run/s7/blk
python3 gen/seed7/binlog.py ex225 --arch bip --G 12 --out run/s7/ex225.aig
python3 gen/seed7/hyp7.py ex208 'ident:-4--1,exp:0-6' -q 16 -r 11 -w 6 --out run/s7/ex208.aig
python3 gen/seed7/fp8.py ex245 dual run/s7/ex245.blif
abc -q 'read_blif run/s7/ex245.blif; strash; write_aiger run/s7/ex245.aig'
python3 gen/seed7/dotarch.py ex250 lza win run/s7/ex250.aig
python3 gen/seed7/prefix.py --bench ex283 --only aff_sk_x --out run/s7
python3 gen/seed7/cablk.py ex297 smdom 3 run/s7/ex297.aig run/s7/blk
abc -q 'read_aiger run/s7/ex297.aig; strash; &get -n; &synch2; &if -g; &b -d; &put; write_aiger run/s7/ex297-d.aig'
```

Use `scripts/verify_seed.py` with the original truth tables to verify and register
a seed. For a check without registration, the equivalent ABC command for ex297 is

```sh
abc -q 'read_truth -xf data/truth/ex297.truth; st; &get; &cec -t run/s7/ex297-d.aig; read_aiger run/s7/ex297-d.aig; print_stats'
```

## Rebuild from the previous front

These searches require local copies of the verified AIGs referenced by the
input TSV. All sources of a benchmark must preserve the same input and output
order. The targets file only supplies depth limits. No reference circuit is
loaded as a seed.

```sh
mkdir -p run/s7
git show eba8746:ladder/FRONTS.tsv > run/s7/before.tsv
PYTHONPATH=scripts python3 - <<'PY' > run/s7/targets.tsv
from frozen_score import frozen_fronts
print("bench", "L", sep="\t")
for b, rows in sorted(frozen_fronts("data/official/virtual_best_solver.tar.gz").items()):
    for level, *_ in rows:
        print(b, level, sep="\t")
PY
python3 gen/remap_outputs.py run/s7/before.tsv --targets run/s7/targets.tsv --width 12 --limit 6 --out run/s7/wide --jobs 4
python3 gen/truth_choices.py run/s7/before.tsv --targets run/s7/targets.tsv --out run/s7/choices
python3 gen/focus_outputs.py run/s7/before.tsv --initial --out run/s7/sub --jobs 4
```

- `remap_outputs.py` samples the shallowest and smallest steps and the largest area drops. It combines outputs from several ABC mappings. See `runs.tsv` for skipped failures and timeouts. In [outputs.tsv](../../ladder/seed7/outputs.tsv), `base18` is the original depth-18 step and `d18-k4` uses K=4 on that step.
- `truth_choices.py` groups internal nodes by truth up to complementation, keeping alternative AND pairs. It considers up to 100,000 source ANDs per benchmark, with at most 16 inputs. This can take several GiB of RAM.
- `focus_outputs.py --initial` tries overlapping output slices on four multipliers and squarers. The second pass remaps critical outputs in groups and individually. A label such as `ex274_21_3_12` names the benchmark, source depth, group index and ABC flow number. Groups 0–2 are the whole circuit, the critical set and the designated slice. Later groups are single outputs.

All searches write a candidate `manifest.tsv`. Check each complete AIG before
feeding it into another search. For the measured second pass, verify the initial
five candidates and export their coordinates to `sub-verified.tsv` with columns
`bench depth ands file` separated by tabs. For the GPU input, supply columns
`arm bench tag file` with arm `sub`, a unique tag per benchmark and absolute paths.
Use an installation of the GPU AIG engine supported by `scripts/polish_compare.py`.

```sh
python3 scripts/polish_compare.py run/s7/gpu-input.tsv run/s7/gpu --caps vbs6
python3 gen/focus_outputs.py run/s7/before.tsv run/s7/gpu/sub/points.tsv run/s7/sub-verified.tsv --out run/s7/focus --jobs 4
```

The [experiment log](../../ladder/seed7/README.md) includes the measured scores.
The source AIGs, truth tables and tool caches stay outside Git. ABC and GPU
versions can affect the remapped graphs and their coordinates.
