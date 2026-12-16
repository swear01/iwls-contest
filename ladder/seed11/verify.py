"""Check the complete front and trace intermediate stages to measured sources."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from verify_round import check_leaders, coord, front, group, main, records


def verify_stages(old):
    ledger = records(HERE / "ledger.tsv")
    sources = {(r["bench"], r["file"]): coord(r) for r in ledger}
    for b, rows in old.items():
        for r in rows:
            path = r["file"].replace(str(Path.home()) + "/", "~/")
            sources[b, path] = coord(r)
    for name in ("early", "stage2", "stage3", "stage4", "stage5"):
        by_bench = group(records(HERE / (name + ".tsv")), "bench")
        assert by_bench.keys() == old.keys()
        for b, rows in by_bench.items():
            for r in rows:
                assert sources[b, r["file"]] == coord(r), (name, r)
            assert front(rows + old[b]) == list(map(coord, rows)), (name, b)


if __name__ == "__main__":
    old, new, vbs = main(HERE, full_front=True)
    check_leaders(HERE, "seed10", old, new, vbs)
    verify_stages(old)
    print("All five intermediate fronts match the candidate sources")
