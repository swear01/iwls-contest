# Round 14 generators and area recovery

Run in a fresh experiment directory with Python 3.10+, ABC on PATH and `R` set to the repository root. `before.tsv` refers to our own round 13 circuits. The numeric depth and area columns are public in this checkout. The files referenced by the last column must exist on the experiment machine for any command that uses donors.

## Shallow floating point and multiplication

```sh
G="$R/gen/seed14"
git -C "$R" show c38fb05:ladder/FRONTS.tsv > before.tsv
mkdir mul add fpmd
for name in mul add fpmd
do
    (cd "$name" && python3 "$G/$name.py")
    python3 "$R/scripts/seed_batch.py" "$name/alternatives.tsv" --before before.tsv --out "$name/checked"
done
python3 "$G/square.py" square.aig --bits 0123 --seed 1 --cap 4
python3 "$G/bf.py" ex213 root.aig --low 0123 --cap 5
```

The multiplication and addition scripts use the relative path `../before.tsv`. The multiplier retains the low outputs and builds the high bits with shared product thresholds. The FP8 adder tries separate exponent-gap and fraction logic, then imports symmetric implementations of prior circuits. The E5M2 generator uses exponent combinations to select a correction and the subnormal rounding path.

The binary16 squarer shares four-input fraction functions. For an input exponent field from 8 to 22, the rounded exponent field is twice the field minus 15, plus one when the fraction reaches 424. Rounding at 424 itself matters. Use the following ABC pass for the `+abcR` variant, then verify its truth table. The GPU results in the ledger use an additional optimization pass.

```sh
abc -q 'read_aiger square.aig; resub -K 16 -N 2; resub -K 10 -N 3 -z; balance; rewrite -z; rewrite; dc2 -l; write_aiger square-r.aig'
```

## Local rewrites

The driver uses the stream protocol in [care.py](../seed11/care.py). The engine projects observable assignments onto two to five signals at the boundary of a removable cone. On those assignments it searches trees with up to five AND gates and up to two ANDs in each branch. It tests two cone sizes at most per root. Tree shape, arrival constraints and the sampled cones limit the search. The result carries no proof of minimum area.

`--neighbors` also allows up to two live gates that depend only on signals in the local basis and lie outside the root's fanout. `--passes` repeats traversal inside the same process. Each candidate is simulated on all inputs by the driver before writing. Independent validation with ABC remains necessary.

```sh
g++ -std=c++17 -O3 "$G/../seed12/resynth.cpp" -o engine
cat > cuts <<'SH'
#!/bin/sh
exec "$(dirname "$0")/engine" "$@" --bounded --products --recover --xor --explore --cuts
SH
chmod +x cuts
sed 's/--cuts/--neighbors --passes 3/' cuts > nearby
sed 's/--explore --cuts/--neighbors --passes 1/' cuts > strict
chmod +x nearby strict
python3 "$G/mirror.py" before.tsv --bench ex250 ex256 --out mirrored
python3 "$G/walk.py" before.tsv --bench ex250 ex256 --engine ./cuts --out walk
python3 "$G/expand.py" before.tsv --bench ex250 ex256 --engine ./nearby --strict ./strict --out expand
python3 "$R/scripts/seed_batch.py" expand/manifest.tsv --before before.tsv --out checked
```

For the control experiment, select the first, middle and last steps with at most 410 ANDs on each benchmark, deduplicating repeated steps. Starting from each selected circuit, perform three consecutive rewrites with seeds 17239, 17796 and 18353. Compare the best area and then depth with and without `--cuts`, including the input itself as a choice. [Measurements](../../ladder/seed14/control.tsv) identify the winning file for each arm.

## Combining the candidates

`mirror.py` permutes operands with the same role and checks all outputs before adding these graphs to the pool of alternative drivers. `walk.py` alternates fresh starts with continuing from the best smaller circuit. `expand.py` explores spare depth in small increments and periodically disables the higher rate of neutral moves. Its depth limit stops just before an existing area drop greater than 6%. The final frontier always uses measured depth.

The round used `stage2.tsv` for symmetry, `stage5.tsv` for the walk and `start.tsv` for the first expansion. Additional passes used the six-traversal wrapper for small inputs and a single traversal for medium circuits. Paths without a home prefix in the [round tables](../../ladder/seed14/README.md) are relative to `~/aig-round6/iwls-ladder/run/seed14/`. Resolve these paths before replay. Use the full experiment directory for the working copies of the tables.
