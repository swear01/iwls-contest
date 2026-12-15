# Round eight seed generators

Use Python 3 and ABC on PATH. Run the examples from an empty scratch directory.
The scripts load the matching reference from the repository. The experiment
keeps AIGs and table caches out of Git.

```sh
G="$PWD/gen/seed8"
mkdir -p run/s8
cd run/s8
python3 "$G/cube.py" ex236 ex236.aig --k 4
python3 "$G/root3.py" ex237 ex237.aig --arch reuse --bits 6 --prec 9 --drop 4
python3 "$G/logs.py" ex225 --q 19 --b 3 --high 5 --mask --out ex225.aig
python3 "$G/logtwo.py" ex204 --arch direct --split 3 --cube 2 --out ex204.aig
python3 "$G/sinh.py" ex228 arc --split -2 --widths 555444 --q 6 --quad --out ex228.aig
python3 "$G/sig.py" ex209 shift 1 --out ex209.aig
python3 "$G/stripe.py" ex208 4 --method bal ex208.aig
python3 "$G/fma.py" ex254.aig --mode sum --fast --late
python3 "$G/fmod.py" phase-phase ex248.aig
abc -q '&r ex208.aig; &dch -f; &if -g; &st; &dch -f; &sopb; &w ex208-post.aig'
```

| Module | Benchmarks | Implementation |
|---|---|---|
| cube | 216, 218, 236, 238 | Group matching cofactors across output bits, or group rows that admit a common displacement with a single correction bit |
| root3 | 217, 219, 237, 239 | Use the exponent residue to choose the fraction function, with shallow parallel banks or calibrated partial products |
| logs | 203, 205, 223, 225 | Predict the output exponent by thresholds and fit the fraction ROM to common rounding intervals. The two binades adjacent to one share the same arithmetic |
| logtwo | 204, 224 | Encode the integer part independently from the rounded fraction, with direct decoders or shared rounding paths |
| sinh | 208, 228 | Switch between near-zero corrections and shared phase, linear or quadratic predictors |
| sig | 209, 210, 229, 230 | Predict the output from a shifted or fitted slope and synthesize the exact residual |
| stripe | 200–205, 208–210, 220–225, 228–230 | Split each output by signed exponent and upper fraction. Synthesize distinct low-fraction functions once, sharing complements and selecting output polarity by arrival time |
| fma | 254 | Reduce nonzero products to three coefficients and align by relative exponent. Compute the rounding masks alongside the gap decoder |
| fmod | 248 | Decode the mod-4 and mod-3 phases for divisors 5 and 7. Specialize the power-of-two and remaining divisor cases |

Each module documents its CLI via `--help`. For example, ex225 uses 19 fractional bits and two fitted tables indexed by overlapping fraction fields. It produced 3,476 ANDs at depth 31 before the GPU stage. ABC versions and mapping choices can change these coordinates.

## Recovering more outputs

The following commands start at the repository root. They require local copies of the AIGs named by the input TSVs. Use the target generation command in [round seven](../seed7/README.md) to build `run/s7/targets.tsv` from the frozen archive. The search reads only benchmark names and target depths from this file.

```sh
mkdir -p run/s8
git show 14b9f20:ladder/FRONTS.tsv > run/s8/before.tsv
python3 gen/seed8/critical.py run/s8/before.tsv --targets run/s7/targets.tsv --out run/s8/critical --limit 5 --bench ex236 ex238 --jobs 2
python3 gen/seed8/refine.py run/s8/before.tsv run/s8/verified.tsv --targets run/s7/targets.tsv --out run/s8/refine
```

The second command needs a separate verified candidate table with tab-separated columns `bench`, `depth`, `ands` and `file`. The input and output orders must agree within each benchmark. Use a fresh output directory per run.

- `critical.py` ranks existing steps by area savings at targets up to six levels earlier, discounting more distant targets. It maps the whole circuit, the late outputs, nearby outputs and small groups of late outputs. Group zero covers all outputs. The search retains locally feasible roots even when other outputs are late.
- `refine.py` adds the new seeds to the previous front, ranks the surviving new steps by possible savings over seven levels and remaps up to four per benchmark. Both searches use the cone union cost from [cone_portfolio.py](../cone_portfolio.py).
- The output manifests contain candidates. Check each whole circuit against the original truth table before using its measured coordinates. The [round-seven instructions](../seed7/README.md) cover ABC verification and the GPU stage. See [round-eight results](../../ladder/seed8/README.md) for the comparison.
