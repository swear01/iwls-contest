# IWLS 2026 depth ladder — verified front snapshot

Snapshot of the depth-ladder results on 2026-12-14, taken from the working tree at
`~/aig-round6/iwls-ladder` (not versioned; the AIG files, truth tables and the frozen VBS archive
live there and are far too large for this repository). This directory holds the **record**: the
per-benchmark verified front, the per-family notes, and the compiled comparison against the VBS.

| file | what it is |
|---|---|
| `FRONTS.md`, `FRONTS.tsv` | our best verified point at every VBS depth of all 100 scored benchmarks, with the `src` label (family/knob/GPU branch) that set each step |
| `NOTES-fam-*.md` | per-family generators, knobs, measured limits, reproduce commands, and the front each family owns |
| `NOTES-gpu-fam-round.md` | the GPU round that added +66 points of score over 20 benchmarks |
| `PLAYBOOK.md` | the depth-ladder workflow (band assignment, GPU stage, hard rules) |
| `report/fronts.pdf` | `report/fronts.tex`: our front versus the frozen VBS front across all 100 benchmarks |
| `report/fronts_grid.png` | the same comparison as one 5 x 20 panel grid, one panel per benchmark (red = frozen VBS, blue = ours; title = bench, score, covered/VBS depths) |

Every point in `FRONTS.*` was registered only after `&cec` against the original truth table
reported equivalence; the score column is the official scorer's per-depth reward average with the
frozen VBS as reference (100 = matching the VBS everywhere). Paths inside these files are relative
to `~/aig-round6/`.

Regenerate from the live tree: `python3 scripts/front_report.py`, then `scripts/front_compare.py`,
`scripts/front_grid.py`, `scripts/report_tex.py` and `pdflatex` twice in `report/`.

Narrative version: the repository wiki (`Home`, `Method`, `Results`, `Reproduce`, `History`).
