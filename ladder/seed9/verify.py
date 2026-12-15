"""Check the full front and follow the cohort selected using round eight alone."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from verify_round import coord, main, records


def check_leaders(old, new, vbs):
    def index(path):
        rows = records(path)
        result = {r["bench"]: r for r in rows}
        assert len(result) == len(rows)
        return result

    def margin(r):
        return float(r["ours"]) - float(r["nup"])

    before = index(HERE.parent / "seed8/joined.tsv")
    after = index(HERE / "joined.tsv")
    assert before.keys() == after.keys() == vbs.keys()
    leaders = index(HERE / "leading.tsv")
    assert leaders.keys() == {b for b, r in before.items() if margin(r) > 0}
    for b, row in leaders.items():
        for stage, points, scores in [
            ("old", old[b], before[b]),
            ("new", new[b], after[b]),
        ]:
            assert int(row[stage + "_steps"]) == len(points)
            assert int(row[stage + "_min_depth"]) == min(coord(x)[0] for x in points)
            assert int(row[stage + "_min_area"]) == min(coord(x)[1] for x in points)
            for name in ["ours", "nup"]:
                key = "prior" if stage == "old" else "new"
                assert row[key + "_" + name] == scores[name]
        delta = margin(after[b]) - margin(before[b])
        assert abs(delta - float(row["gap_change"])) < 1e-7

        def area(points, cap):
            return min(
                (a for d, a in map(coord, points) if d <= cap), default=float("inf")
            )

        for key, caps in [
            ("fixed", [d for d, *_ in vbs[b]]),
            ("all", {coord(x)[0] for x in old[b] + new[b]}),
        ]:
            gains = sum(area(new[b], cap) < area(old[b], cap) for cap in caps)
            assert gains == int(row["improved_" + key]), (b, key)
    runs = records(HERE / "mappings.tsv")
    assert {(r["bench"], r["depth"]) for r in runs if r["status"] != "ok"} == {
        (r["bench"], r["depth"])
        for r in runs
        if r["flow"] == "tiny" and r["status"] == "ok"
    }
    print(
        f"Verified {len(leaders)} prior leads, {sum(margin(after[b]) > 0 for b in leaders)} retained"
    )


if __name__ == "__main__":
    check_leaders(*main(HERE, full_front=True))
