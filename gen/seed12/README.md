# Round 12 generators and logic sharing

Run from the checkout root with Python 3.10 or newer, ABC on PATH and the reference modules under `ref/`. Use a fresh output directory for each run. The following commands build raw circuits. [The ledger](../../ladder/seed12/ledger.tsv) also includes ABC variants, GPU branches, and later combinations, so a raw size can exceed the final size.

```sh
G="$PWD/gen/seed12"
mkdir -p run/sample12
cd run/sample12
python3 "$G/add.py" ex245 ex245.aig --style fact
python3 "$G/act.py" ex228 --mode l --b 3 --h 2 --out ex228.aig
python3 "$G/bf.py" ex214 ex214.aig --k 0 --mode 21 --fast
python3 "$G/cbrt.py" ex239 ex239.aig --config 4511 --passes 2 --speed 23
python3 "$G/div.py" 8 Glide/j5 ex269.aig
python3 "$G/dot.py" twos ex250.aig --fold --fast
python3 "$G/exp.py" ex221 fit --q 17 --early --radix 5 --index 7 --prec 7 --curve 0 --drop 6 --out ex221.aig
python3 "$G/fpmd.py" ex246 edge-rush-share ex246.aig
python3 "$G/half.py" ex234 --bits 5 --q 2 --drop 2 --c 1 --groups 3 --passes 5 --adder fastarr --out ex234.aig
python3 "$G/mul.py" ex255 --arch pair --seed 2758 --out mul
python3 "$G/sqrt.py" ex277 ex277.aig --arch mix --cut 3 --schedule 2 --gray 0 --fast 9
```

The floating-point generators share mantissa logic across exponent cases, specialize saturation and rounding near boundaries, or fit rows with common displacements. The dot product shares carry logic between addition and magnitude comparison. The multiplier exploits correlated columns. The divider selectively updates remainder bits. The square root tries three comparisons in parallel to decide two result bits.

## Local replacements

Continue in the sample directory. `pair.py` evaluates all four settings of two internal gates and keeps the assignments that preserve every output for each input vector. `--shared` searches for a common product, and `--cascade` permits a dependency between the two replacements.

```sh
python3 "$G/pair.py" ex277.aig ex277-pair.aig --shared --cascade
g++ -O3 -std=c++17 "$G/resynth.cpp" -o resynth
python3 "$G/../seed11/care.py" ex250.aig ex250-first.aig --engine ./resynth
cat > bounded <<'SH'
#!/bin/sh
exec "$(dirname "$0")/resynth" "$@" --bounded --products
SH
chmod +x bounded
python3 "$G/../seed11/care.py" ex250.aig ex250-re.aig --engine ./bounded --seed 3271
```

The C++ program reads the gate stream from `care.py`. It flips each gate in turn to find the inputs where any output changes. The replacement may use any live wire outside the freed logic and the gate's fanout, even one numbered later. The engine rebuilds the order and checks timing after each accepted edit. The Python driver simulates the result on all inputs.

Seed zero asks for strict area savings. A nonzero seed changes traversal order and occasionally permits a neutral edit. `--bounded` limits search effort, and `--products` also tests two ANDs combined by OR, in either phase. These are heuristic searches. The `products` batch ran up to 15 passes per circuit with seeds 3271, 3290, 3309 and so on. A change in that batch can come from any of the enabled moves.

## Choosing shared logic across circuits

A front TSV needs `bench`, `depth`, `ands` and `file` columns with one circuit per benchmark and depth. The AIGs themselves must be available. With the experiment host's circuits and the same working directory, run the following commands. OR-Tools is only used by `extract.py`.

```sh
git show b19e87e:ladder/FRONTS.tsv > before.tsv
git show e35e6e9:ladder/FRONTS.tsv > older.tsv
python3 "$G/share.py" before.tsv --donors older.tsv --bench ex277 --out shared
uv run --with ortools==9.15.6755 python "$G/extract.py" before.tsv --donors older.tsv --bench ex277 --radius 3 --seconds 0.55 --out selected
```

`share.py` groups source signals by exact function up to complement. It adds reassociated and factored ANDs, then accounts for a common divisor once when changing several roots. Compare `--method control`, `cuts` and `joint` on the same inputs. `extract.py` uses CP-SAT to select one driver per live internal class. An edge requires both children to be active and earlier in the depth order. The solver charges each active class once, limits depth and requires a strict area improvement. `OPTIMAL` applies only to the sampled pool. A time limit can yield a feasible solution or no result. Timing changes can affect which circuits are saved.

The [round tables](../../ladder/seed12/README.md) trace the experiments. Paths starting with `~/` refer to the experiment host. Resolve other AIG paths against its round directory before passing a stored intermediate table to a generator. Validate each proposed circuit with ABC against its original truth table before using it.
