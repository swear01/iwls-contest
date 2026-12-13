# IWLS 2027

Official call: <https://www.iwls.org/iwls2027/> (contest PDF and `iwls27.genlib` are linked there).

## What changes from 2026

* Same 100 truth tables (ex200–ex299).  Same Pareto, VBS and delay-by-delay scoring.
* **Submissions** are mapped BLIF (`.gate` lines only) over `iwls27.genlib`, named `ex2NN_DDD.blif`.
* **Library.** Each cell is an AOI or OAI gate with at most 3 terms, each term at most 3 inputs,
  and at most 6 inputs in total.  NAND4 and NOR4 are also allowed.
  * There are no XOR or MUX cells.  These are built from AOI22/OAI22 plus inverters.
* **Area** = 2 transistors per input pin.  Inverters and buffers count.
* **Delay** = static timing.  Each gate adds D + (F − 1):
  * D = max(largest term size, number of terms);
  * F = number of driven pins, where each primary output counts 1.
  * Primary inputs arrive at 0 and pay no load penalty.  High-fanout internal nets should be
    buffered (inverter trees).
* **Equivalence check:** `read_genlib iwls27.genlib; read_blif f.blif; strash; &get; &cec -t exNNN.truth`.

## Files

| File | What |
|---|---|
| `sta.py` | Implements the area/delay model above for a mapped BLIF.  It matches ABC `print_stats` on ABC-mapped netlists |
| `baseline_map.py` | Maps the truth table and any given AIGs with a few ABC recipes, verifies the result, costs it, and keeps the Pareto set as `ex2NN_DDD.blif` |

The official `iwls27.genlib` starts with a UTF-8 BOM.  `tools/fetch_data.sh` strips it, because
ABC otherwise reads "no gates".

## Next steps

* Feed the 2026 AIG frontiers (semantic + GPU) into the mapper instead of the truth table.
* Fanout buffering and logic replication on critical nets.
* XOR-heavy logic (parity, CA, chi) now costs 12 transistors per XOR2.  Shared inverted inputs
  and AOI22-friendly structures matter.
