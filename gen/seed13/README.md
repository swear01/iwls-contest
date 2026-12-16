# Round 13 synthesis

Run the examples in a fresh directory outside the checkout. Set `R` to the checkout root, put ABC on PATH, and use Python 3.10 or newer. The examples use only our own verified circuits as donors. Numeric VBS areas are comparison targets.

## Shallow circuits

```sh
G="$R/gen/seed13"
python3 "$G/shallowfp.py"
python3 "$R/scripts/seed_batch.py" alternatives.tsv --out checked
python3 "$G/croot.py" ex237 cube.aig --low 3012 --seed 0
python3 "$G/croot.py" ex239 inverse.aig --low 0123 --cap 5
```

The reciprocal and root generators share Boolean functions of four selected fraction bits. Equal truth patterns use a common implementation, including complements. The remaining fraction bits select rows. For cube roots, three lanes compute candidates concurrently and the exponent residue selects a lane. Each generator checks the complete input domain. The batch command measures the circuits independently with ABC. Use a fresh directory for each generator that writes a manifest.

The following commands assume paths to AIGs on the experiment host. In the tracked [stage tables](../../ladder/seed13/), expand `~/` and resolve relative AIG paths against the experiment directory first. The working copies of the tables on that host already contain absolute paths.

```sh
D="$HOME/aig-round6/iwls-ladder/run/seed13"
mkdir products
(cd products && python3 "$G/mul.py" "$D/stage5.tsv")
python3 "$G/critical.py" "$D/stage5.tsv" ex264@18 ex259@18 --split --seeds 4 --jobs 2 --out groups
python3 "$G/critical.py" "$D/probe1.tsv" ex264@18 ex259@18 --split --intensive --seeds 2 --extra 4 --area 900 --donors "$D/before.tsv" "$D/early.tsv" "$D/../seed12/stage3.tsv" "$D/../seed12/before.tsv" --jobs 2 --out more
```

For the 7-bit multipliers, `mul.py` retains the low nine outputs of a 16-level seed. It shares comparisons of both operand magnitudes against the same constants and recovers the higher output bits using product intervals. For the 8-bit multipliers, `critical.py` remaps the late outputs of nearby deeper circuits in groups. The split mode also maps single outputs and overlapping triples. A beam search minimizes the number of distinct ANDs across selected cones. `probe1.tsv` combines the broad search with the first grouped pass. Validate each new manifest before using it.

## Trading spare depth for area

```sh
g++ -std=c++17 -O3 "$G/../seed12/resynth.cpp" -o engine
cat > search <<'SH'
#!/bin/sh
exec "$(dirname "$0")/engine" "$@" --bounded --products --recover --xor
SH
chmod +x search
python3 "$G/slack.py" "$D/early.tsv" --bench ex250 ex277 --engine ./search --out relax
python3 "$R/scripts/seed_batch.py" relax/manifest.tsv --before "$D/early.tsv" --out checked-relax
```

The default pass tests up to five extra levels while the old area drops by at most 2.6%. A seed can use its remaining allowance across several rewrites. The actual measured depth determines eligibility. For the repeated pass use `stage4.tsv`, add `--explore` to the engine wrapper, and pass `--repeat` to the Python driver. This allows up to eight levels before a drop greater than 1.5%. For the larger circuits use `stage5.tsv`, the original wrapper and `--extend`.

The engine can reuse parts of the old cone with `--recover`. It counts the gates kept alive by each proposed wire pair. With `--xor`, two projected truth words filter possible parity pairs and a full care-set check verifies each match. The projections can collide. They never suffice to accept a rewrite.

`divisors.py` proposes equal functions from pairs of nearby wires in multiple implementations. `pool.py` applies the CP-SAT selection from round 12 with those extra choices. Solver time limits and the sampled neighborhood restrict the search.

```sh
uv run --with ortools==9.15.6755 python "$G/pool.py" "$D/early.tsv" --donors "$D/before.tsv" "$D/../seed12/stage5.tsv" "$D/../seed12/before.tsv" --bench ex277 --out selected
python3 "$G/dot.py" dot.aig --block 3 --dual --lsb --abc 32
python3 "$G/add.py" ex245 add.aig --style binary
python3 "$G/residue.py" 12 6 sqrt.aig --gray
```
