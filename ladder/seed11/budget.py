"""Measure the gap to 95. Scaled coordinates are hypothetical and never registered."""

import argparse
import csv
import runpy
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from score_joined import BENCHES, ROOT, evaluate, measure, read_front, validate


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--official", type=Path, default=ROOT / "data/official")
    p.add_argument("--front", type=Path, default=HERE.parent / "FRONTS.tsv")
    args = p.parse_args()
    scorer = runpy.run_path(str(args.official / "score_iwls2026.py"))
    with ThreadPoolExecutor(6) as pool:
        teams = dict(
            pool.map(measure, sorted((args.official / "submissions").glob("*.tar.gz")))
        )
    validate(teams, scorer, args.official)
    ours = read_front(args.front, set(BENCHES))
    with (HERE / "joined.tsv").open() as stream:
        expected = {
            x["bench"]: float(x["ours"]) for x in csv.DictReader(stream, delimiter="\t")
        }
    print("Hypothetical area reduction (%), joined score, joint depth count")
    for percent in [0, 2, 4, 6, 8, 9, 10, 12]:
        scaled = {
            b: [(d, ((100 - percent) * a + 99) // 100, f) for d, a, f in rows]
            for b, rows in ours.items()
        }
        scores, totals, counts = evaluate({**teams, "ours": scaled}, scorer)
        if not percent and any(
            abs(expected[b] - scores["ours"][b]) > 1e-8 for b in BENCHES
        ):
            raise ValueError("The selected front does not match this round")
        print(percent, f"{totals['ours']:.6f}", sum(counts.values()))
    # Each problem contributes equally and cannot exceed 100 in a joined run.
    ranked = sorted(expected.values())
    print("Benchmarks raised to 100, upper bound with others fixed")
    for count in [5, 10, 20, 25, 26, 30]:
        print(count, f"{mean([100] * count + ranked[count:]):.6f}")


if __name__ == "__main__":
    main()
