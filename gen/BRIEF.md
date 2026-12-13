# iwls-sem: semantic seed generators (shared brief for every generator worker)

Goal: for IWLS 2026 benchmarks whose function is now known exactly, write **hand-designed,
parameterized seed generators** that exploit the known semantics, so the seeds beat the
generic ABC seeds (`collapse; strash`, `collapse; sop; fx; strash`, `collapse; muxes; strash`)
on the frozen VBS score, before and after our GPU optimizer.  No LLM calls; do not guess functions.

## Inputs you may use
- `data/truth/exNNN.truth` — the original contest tables (read-only).  Line j = output j,
  2^n chars, rightmost char = minterm 0, input i = bit i of x.
- `ref/exNNN.py` — an exact executable model `f(x:int)->int` of every benchmark (bit-exact on
  the full domain).  Use it to read off exact special-value rules (NaN, subnormals, saturation,
  rounding, divide-by-zero) and as the golden model in your self-tests.
  ex295–ex299: `ref/unified_ca.py` (`f(x, n)`, n rounds).
- `data/vbs_fronts.tsv` — the frozen VBS front per bench (`depth:ands` pairs).  **Score** per bench =
  mean over the VBS depths L of `floor(100 * VBS_AND(L) / min{our AND at depth <= L})`, 0 if we have no
  point at depth <= L.  So a seed deeper than the deepest VBS depth scores 0, and both shallow and
  small points matter.  The GPU stage (run later by the coordinator) will re-optimize every seed
  with depth caps D+{0,2,5,10,20}, so a *good structure* matters more than the last few ANDs.
- `gen/aiglib.py` — tiny strashed AIG builder (`AND/OR/XOR/MUX/MAJ/AND_n/XOR_n`, `write`, and
  bit-parallel `simulate` + `reference_columns` for fast full-domain self-checks).
  Yosys (`/usr/local/bin/yosys`) is also available if you prefer RTL:
  `yosys -q -p "read_verilog -sv f.v; synth -top seed -flatten; aigmap; opt_clean; write_aiger -zinit o.aig"`
  with `module seed(input [N-1:0] x, output [M-1:0] y)`.  Either is fine; direct AIG gives you control.
- `abc` for experiments (e.g. `&deepsyn`, `&dch; &if`) is allowed **only as a post-pass on your own
  semantic structure**, and must be recorded as a separate variant name (e.g. `mul/booth+dch`) so the
  report can separate "semantic structure" from "ABC polishing".

## What to deliver (per family)
- `gen/<family>.py` — generator, parameterized by width/format/function; one command regenerates
  all its seeds: `python3 gen/<family>.py --out seeds/<family>` .
- Several variants per bench where structure choices matter (e.g. array vs Wallace/Dadda vs Booth,
  ripple vs parallel-prefix final adder, restoring vs non-restoring, LUT/table vs polynomial), so that
  both a shallow and a small point exist.  Name them `<family>/<variant>`.
- Every seed AIG must be registered through
  `python3 scripts/verify_seed.py exNNN seeds/<family>/exNNN_<variant>.aig --src <family>/<variant> --gen-seconds S`
  which runs ABC `&cec` against the original truth table and appends to `seeds/points.tsv` only if
  equivalent.  **Never** hand-edit points.tsv.  Inequivalent seeds are not allowed into the GPU stage.
- `gen/<family>.md` — short notes: structures tried, per-bench best raw AND@depth vs VBS and vs ABC
  generic seeds (from `run/abc/points.tsv` when present), what helped, what did not, and why.

## Rules
- Write only under `./` (your own `gen/<family>*`, `seeds/<family>/`, scratch in
  `seeds/<family>/tmp`).  Do not touch `iwls-seed/`, `iwls-astra/`, `blindtt-solo/` or the AIG repo.
- Do not start Codex/GPT sessions or `codex exec`.  No LLM calls from scripts.
- Do not use the GPU (the coordinator runs the GPU stage with one lock).  CPU only, be nice:
  `nice -n 10`, at most 8 parallel processes.
- Don't build per-minterm tables from the truth file as a "seed" (that's what `collapse` already
  does); the point is semantic structure.  Tables *derived from the function* for a small sub-domain
  (e.g. a mantissa LUT for an FP unary core) are fine and expected where that is the natural design —
  just say so in the notes.
- Final reply: keep it under ~1,000 characters: benches covered, per-bench best raw seed AND@depth,
  file locations, open issues.
