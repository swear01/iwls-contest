# Blind task: identify one Boolean function

`table.tt` holds one multi-output Boolean function, given only as a truth table.

## Format

- One line per output. Line 1 is output 0, line 2 is output 1, and so on.
- Each line is a binary string of length 2^n, where n is the number of inputs.
- The **rightmost** character is the output value for input assignment 0. The character k positions from the right (0-based) is the value for assignment k, where input i is bit i of k (input 0 is the LSB).
  - Example: the 2-input line `0010` is `x0 AND NOT x1`.

Nothing else is known about this function: no name, no source, no hints.

## What to do

Find out which higher-level function this table computes. Choose your own methods. You may write analysis tools, compute features, and form and test hypotheses.

Useful ideas include:
- grouping inputs into words;
- testing arithmetic relations;
- symmetry, unateness and support analysis;
- sparse probing;
- trying candidate formulas.

A result is **verified** only if executable code for the candidate formula reproduces every bit of every output over the complete input domain. Code that reads from or replays the truth table does not count.

## Output

Write everything under `work/`.

- `work/result.tsv` with a header line and one row:
  `n_in  n_out  status  function  formats  special_rules  confidence  evidence`
  - `status` is one of:
    - `verified`: an executable candidate matches all bits;
    - `family`: the family is known but not every bit matches; give the mismatch rate;
    - `partial`: only some outputs are explained;
    - `unknown`.
- `work/candidate.py`, if you have an executable candidate. It defines `f(x: int) -> int`, returning the output vector as an int with bit j = output j. It must not read any file.
- `work/verify.py`, which checks `candidate.py` against `table.tt` over the full domain and prints the number of mismatching bits.
- `work/NOTES.md`, which describes the methods you used and what you tried.
