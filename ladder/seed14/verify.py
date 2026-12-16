"""Check the complete front and trace intermediate stages to measured sources."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from verify_round import check_leaders, coord, front, group, main, records


def verify_stages(old, new):
    ledger = records(HERE / "ledger.tsv")
    sources = {(r["bench"], r["file"]): coord(r) for r in ledger}
    for b, rows in old.items():
        for r in rows:
            path = r["file"].replace(str(Path.home()) + "/", "~/")
            sources[b, path] = coord(r)
    controls = records(HERE / "control.tsv")
    by_start = group(controls, "bench")
    for b, trials in by_start.items():
        for depth, group_rows in group(trials, "old_d").items():
            start = next(r for r in old[b] if r["depth"] == depth)
            assert len(group_rows) == 2
            assert {r["mode"] for r in group_rows} == {
                "plain",
                "cuts",
            }
            for r in group_rows:
                assert r["old_a"] == start["ands"]
                assert sources[b, r["file"]] == coord(r)
                assert all(x <= y for x, y in zip(coord(r), coord(start)))
    assert len(controls) == 322
    previous = old
    for name in (
        "early",
        "stage2",
        "stage3",
        "stage4",
        "stage5",
        "broad",
        "start",
        "firstwave",
        "checknow",
        "lastpreview",
        "combined",
    ):
        by_bench = group(records(HERE / (name + ".tsv")), "bench")
        assert by_bench.keys() == old.keys()
        for b, rows in by_bench.items():
            for r in rows:
                assert sources[b, r["file"]] == coord(r), (name, r)
            assert front(rows + previous[b]) == list(map(coord, rows)), (name, b)
        previous = by_bench

    for b, rows in new.items():
        assert front(rows + previous[b]) == list(map(coord, rows)), b
        for r in rows:
            path = r["file"].replace(str(Path.home()) + "/", "~/")
            if r["src"].startswith("seed14/"):
                path = path.split("/run/seed14/", 1)[1]
            assert sources[b, path] == coord(r), (b, path)


def verify_shallow(old, new, vbs):
    broad = group(records(HERE / "broad.tsv"), "bench")
    expected = []
    for b, targets in sorted(vbs.items()):
        for level, ref, *_ in targets:
            offset = level - targets[0][0]
            if offset > 2:
                break
            areas = [
                min(int(r["ands"]) for r in bank[b] if int(r["depth"]) <= level)
                for bank in (old, broad, new)
            ]
            assert areas[0] >= areas[1] >= areas[2]
            expected.append([b, level, offset, ref, *areas])
    assert [[str(v) for v in row] for row in expected] == [
        list(r.values()) for r in records(HERE / "shallow.tsv")
    ]
    means = [
        sum(min(100, 100 * r[3] // r[k]) for r in expected) / len(expected)
        for k in (4, 5, 6)
    ]
    print(
        f"Shallow targets {len(expected)}, fixed point averages",
        *(f"{s:.4f}" for s in means),
    )


if __name__ == "__main__":
    old, new, vbs = main(HERE, full_front=True)
    check_leaders(HERE, "seed13", old, new, vbs)
    verify_stages(old, new)
    verify_shallow(old, new, vbs)
    print("All eleven intermediate fronts match the candidate sources")
