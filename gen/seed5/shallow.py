"""Replay the two useful round-five ABC remaps on one or more source circuits."""

import argparse
import csv
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

FLOWS = {
    "g3": "&st; &if -g; &st; &dch -f; &if -g; &st; &dch -f; &if -g",
    "lut": "&st; &if -K 4 -C 32; &mfs -W 6; &st; &if -g; &st; &dch -f; &if -g; &st; &b -d",
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=[f"ex{i}" for i in range(280, 285)])
    p.add_argument("inputs", nargs="+", type=Path)
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    args.out.mkdir(parents=True)
    with (args.out / "manifest.tsv").open("w") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(["bench", "knob", "file", "source"])
        for i, src in enumerate(args.inputs):
            for tag, flow in FLOWS.items():
                name = f"{args.bench}_{i}_{tag}.aig"
                with TemporaryDirectory() as tmp:
                    shutil.copyfile(src, Path(tmp) / "in.aig")
                    subprocess.run(
                        ["abc", "-q", f"&r in.aig; {flow}; &w out.aig"],
                        cwd=tmp,
                        check=True,
                    )
                    shutil.copyfile(Path(tmp) / "out.aig", args.out / name)
                writer.writerow([args.bench, f"prefix/{tag}{i}", name, src.resolve()])


if __name__ == "__main__":
    main()
