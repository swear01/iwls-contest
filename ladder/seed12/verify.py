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
    previous = old
    for name in ("early", "stage2", "stage3", "stage4", "stage5"):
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
            if r["src"].startswith("seed12/"):
                path = path.split("/run/seed12/", 1)[1]
            assert sources[b, path] == coord(r), (b, path)


if __name__ == "__main__":
    old, new, vbs = main(HERE, full_front=True)
    check_leaders(HERE, "seed11", old, new, vbs)
    verify_stages(old, new)
    print("All five intermediate fronts match the candidate sources")
