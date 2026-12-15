# Exact floating-point seeds from reachable inputs

Run these commands from the repository root with ABC on PATH. Each generator simulates
all 65,536 input words against the corresponding model in `ref/` before writing its AIG.

```sh
for b in ex200 ex202 ex220 ex222; do
    python3 gen/fpexp_fit.py "$b" --out "seeds/fit/$b.aig"
done
for adder in arrc0 ripple; do
    python3 gen/fpexp_fit.py ex220 --linear 6 --adder "$adder" --out "seeds/fit/ex220-$adder.aig"
    python3 gen/fpexp_fit.py ex222 --linear 7 --adder "$adder" --out "seeds/fit/ex222-$adder.aig"
    for b in ex206 ex207 ex226 ex227; do
        python3 gen/fptrig_fit.py "$b" --adder "$adder" --out "seeds/fit/$b-$adder.aig"
    done
done
```

Before GPU optimisation, check each output against the original contest truth table.
For example, after fetching contest data, check ex207 with the following command.

```sh
abc -q 'read_truth -xf data/truth/ex207.truth; st; &get; &cec -t seeds/fit/ex207-arrc0.aig; read_aiger seeds/fit/ex207-arrc0.aig; print_stats'
```

Require the equivalence message and record the AND and level counts from ABC.
The following raw results use the commands above. ABC versions can change the size of
the synthesised tables.

| Benchmark | Function | Threshold AND @ depth | Linear, arrc0 | Linear, ripple |
|---|---|---:|---:|---:|
| ex200 | bf16 exp | 1532 @ 51 | | |
| ex202 | bf16 exp10 | 1547 @ 52 | | |
| ex206 | bf16 sine | | 6257 @ 100 | 5808 @ 149 |
| ex207 | bf16 tangent | | 7227 @ 102 | 6818 @ 147 |
| ex220 | fp16 exp | 5151 @ 58 | 3527 @ 69 | 3002 @ 137 |
| ex222 | fp16 exp10 | 5345 @ 59 | 3707 @ 70 | 3192 @ 137 |
| ex226 | fp16 sine | | 8899 @ 99 | 8368 @ 151 |
| ex227 | fp16 tangent | | 10883 @ 102 | 10394 @ 153 |

## Choosing a structure

For exp and exp10, multiply the significand by a fixed approximation to the log-base-2
conversion factor, shift according to the exponent and complement negative arguments.
Fit the rounding thresholds to the reachable arguments after truncation. For each
bucket, the last low field returning the base and the first returning base plus one
bound the threshold. The fit fails if they overlap. Saturation is decided directly
from the input magnitude.

For larger tables, use `--linear` to set the number of address bits. Fit a nonnegative
integer slope by minimising the spread of the intercepts, then choose an intercept
that satisfies the most rounding intervals. A shared multiplier evaluates the segment.
An XOR mask corrects the remaining exceptional input words before exponent packing.

For sine and tangent, reduce the angle using a per-exponent constant for 2/pi, fold
the result and normalise the distance to the nearest quadrant boundary. The table
address combines segment direction, a clipped leading-zero count and high bits of
the normalised distance. Reverse the local coordinate on decreasing segments to
share an unsigned multiplier. Odd symmetry lets each exception cover both signs.

## Provenance

The GPU stage used `scripts/polish_compare.py --caps vbs6`. The live
`iwls-ladder/run/seed5/gpuN.tsv` manifests point to the actual inputs. Batches 1 and 3
also used experimental exponential packers and ABC-remapped prefix circuits. Their
exact files remain in the live experiment tree. Batches 2, 4, 5 and 6 use the common
generators above. See [issue #2](https://github.com/swear01/iwls-contest/issues/2).
