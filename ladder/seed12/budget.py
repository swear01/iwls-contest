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
from frozen_score import frozen_fronts
from score_joined import BENCHES, ROOT, evaluate, measure, read_front, validate


def compare(before, ours, teams, scorer, frozen):
    """Rebuild each experimental arm from its own candidates and the same baseline."""
    with (HERE / "ledger.tsv").open() as stream:
        ledger = list(csv.DictReader(stream, delimiter="\t"))
    pareto = scorer["pareto_filter"]
    reward = scorer["per_delay_scores"]
    print("Candidate group, fixed score, joined score, joint depth count")
    for name, include in [
        ("baseline", lambda r: False),
        ("semantic", lambda r: r["group"] == "semantic"),
        ("rebuild", lambda r: r["group"] == "rebuild"),
        ("combined", lambda r: r["group"] != "blend"),
        ("limited", lambda r: int(r["depth"]) <= frozen[r["bench"]][-1][0]),
        ("full", lambda r: True),
    ]:
        candidates = {b: list(p) for b, p in before.items()}
        for r in ledger:
            if include(r):
                candidates[r["bench"]].append(
                    (int(r["depth"]), int(r["ands"]), r["file"])
                )
        front = {b: pareto(sorted(rows)) for b, rows in candidates.items()}
        if name == "full" and any(
            [r[:2] for r in front[b]] != [r[:2] for r in ours[b]] for b in BENCHES
        ):
            raise ValueError("Ledger and baseline do not reproduce the selected front")
        fixed = mean(
            mean(min(100, r) for r in reward(front[b], frozen[b])) for b in BENCHES
        )
        _, totals, counts = evaluate({**teams, "ours": front}, scorer)
        print(name, f"{fixed:.6f}", f"{totals['ours']:.6f}", sum(counts.values()))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--official", type=Path, default=ROOT / "data/official")
    p.add_argument("--front", type=Path, default=HERE.parent / "FRONTS.tsv")
    p.add_argument(
        "--before", type=Path, help="Also compare candidate groups with round 11"
    )
    args = p.parse_args()
    scorer = runpy.run_path(str(args.official / "score_iwls2026.py"))
    with ThreadPoolExecutor(6) as pool:
        teams = dict(
            pool.map(measure, sorted((args.official / "submissions").glob("*.tar.gz")))
        )
    validate(teams, scorer, args.official)
    ours = read_front(args.front, set(BENCHES))
    if args.before:
        compare(
            read_front(args.before, set(BENCHES)),
            ours,
            teams,
            scorer,
            frozen_fronts(args.official / "virtual_best_solver.tar.gz"),
        )
    with (HERE / "joined.tsv").open() as stream:
        expected = {
            x["bench"]: float(x["ours"]) for x in csv.DictReader(stream, delimiter="\t")
        }
    print("Hypothetical area reduction (%), joined score, joint depth count")
    for percent in [0, 2, 4, 5, 6, 7, 8, 9, 10, 12]:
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
    for count in [5, 10, 15, 16, 17, 18, 19, 20, 25, 30]:
        print(count, f"{mean([100] * count + ranked[count:]):.6f}")


if __name__ == "__main__":
    main()
