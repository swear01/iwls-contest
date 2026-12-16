# IWLS 2026 depth ladder — verified front snapshot

[Method index and replay](METHODS.md) · [Butterfly investigation](../experiments/2026-butterfly/README.md) · [Wiki](https://github.com/swear01/iwls-contest/wiki)

The 2026-12-16 snapshot compares 100 benchmarks at the 2,186 depths in the frozen VBS
archive. The live registry and AIGs remain under `~/aig-round6/iwls-ladder` and its sibling
directories. This repository tracks the verified coordinates, their provenance and the report.

| file | what it is |
|---|---|
| `FRONTS.md`, `FRONTS.tsv` | our best verified point at every VBS depth of all 100 scored benchmarks, with the `src` label (family/knob/GPU branch) that set each step |
| `NOTES-fam-*.md` | per-family generators, knobs, measured limits, reproduce commands, and the front each family owns |
| `NOTES-gpu-fam-round.md` | the GPU round that added +66 points of score over 20 benchmarks |
| `PLAYBOOK.md` | the depth-ladder workflow (band assignment, GPU stage, hard rules) |
| `report/fronts.pdf` | `report/fronts.tex`: our front versus the frozen VBS front across all 100 benchmarks |
| `report/fronts_grid.png` | the same comparison as one 5 x 20 panel grid, one panel per benchmark (red = frozen VBS, blue = ours; title = bench, score, covered/VBS depths) |

ABC verifies equivalence against the original truth tables with `&cec` and measures area
and depth with `print_stats`. The `file` column uses paths relative to the experiment
owner's home directory. Scoring the snapshot requires only the official archive and
scorer from `tools/fetch_data.sh`.

## Reproduce the comparison

From the repository root, run the following commands to compare against the previous snapshot.

```sh
mkdir -p run
git show c38fb05:ladder/FRONTS.tsv > run/before.tsv
python3 scripts/score_ladder.py run/before.tsv ladder/FRONTS.tsv
```

At each fixed depth the uncapped score uses the official integer reward. The capped
score limits that reward to 100. The ratio metric uses the area ratio capped at 2
before rounding. Each metric averages within a benchmark first. The joined simulation
rebuilds the VBS using the union of the published points and our front.

The report and grid use fixed depths. The two extended scores in `report/summary.txt`
are retained for comparison with earlier runs. They require the full live registry,
including dominated depths beyond the last VBS point. The default live reporting scripts
include these extra depths. To reproduce the fixed comparison, restrict each benchmark
to the published depths before averaging.

From round nine onward the snapshot keeps the full verified Pareto front,
including smaller circuits beyond the last frozen depth. These points can
change the depth set in the simulation. They cannot affect the fixed comparison.

## Simulate adding a team

Run this from the repository root after fetching the official data. ABC must be on PATH.

```sh
python3 scripts/score_joined.py --tsv run/joined.tsv run/before.tsv ladder/FRONTS.tsv
```

Each simulation uses the twelve original teams plus one snapshot. The script
measures the published circuits with ABC, checks all 1,200 official scores and
12 final averages, and only then rebuilds the VBS including the snapshot.
The result is a retrospective simulation. Equivalence is taken from the
official archive exclusions and the verified snapshot.

For the rank comparison use the `joined_abc_*` fields in the summary. The
historical `joined_vbs_simulation` field from `score_ladder.py` uses the frozen
archive headers. At level 15 in ex211, ex216 and ex253 the header count is one
larger than ABC measures. This changes the joined depth set. Keep the same
frozen archive for comparisons with past capped scores.

See [round fourteen](seed14/README.md) for the architecture study and the
[generator commands](../gen/seed14/README.md) for reproduction. Earlier results
are in [round thirteen](seed13/README.md), [round twelve](seed12/README.md), [round eleven](seed11/README.md), [round ten](seed10/README.md), [round nine](seed9/README.md), [round eight](seed8/README.md), [round seven](seed7/README.md), [round six](seed6/README.md) and
[issue #2](https://github.com/swear01/iwls-contest/issues/2).
