#!/usr/bin/env python3
"""Freeze VBS metadata and validate experiment output using the official ABC commands."""

import csv
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from contest.score_iwls2026 import FILENAME_RE, RE_AND, RE_LEV, pareto_filter


def abc(command: str, timeout: int) -> str:
    result = subprocess.run(
        ["abc", "-q", command], capture_output=True, text=True, timeout=timeout, check=True
    )
    return result.stdout + result.stderr


def abc_path(path: str | Path) -> str:
    # ABC splits its own command string after the shell argument is parsed.
    value = str(Path(path).resolve())
    if any(character in value for character in '";\n\r'):
        raise ValueError(f"Unsupported path for ABC: {value!r}")
    return f'"{value}"'


def stats(aig: Path, timeout: int = 30) -> tuple[int, int]:
    output = abc(f"read_aiger {abc_path(aig)}; print_stats", timeout)
    area = RE_AND.search(output)
    depth = RE_LEV.search(output)
    if not area or not depth:
        raise ValueError(f"ABC could not measure {aig}: {output.strip()}")
    return int(area[1]), int(depth[1])


def verify(truth: str | Path, aig: str | Path, timeout: int = 300) -> dict:
    result = {"verified": False, "ands": None, "depth": None}
    try:
        command = f"read_truth -xf {abc_path(truth)}; st; &get; &cec -t {abc_path(aig)}"
        output = abc(command, timeout)
        lines = output.splitlines()
        if any(line.startswith("Networks are NOT equivalent.") for line in lines):
            return dict(result, cec="not equivalent")
        if not any(line.startswith("Networks are equivalent.") for line in lines):
            return dict(result, cec="undecided", abc_output=output.strip())
        ands, depth = stats(Path(aig))
    except subprocess.TimeoutExpired as err:
        return dict(result, cec=f"ABC timed out after {err.timeout} s")
    except (OSError, subprocess.CalledProcessError, ValueError) as err:
        return dict(result, cec=f"ABC error: {err}")
    return dict(result, verified=True, ands=ands, depth=depth, cec="equivalent")


def describe(graph: Path) -> tuple[str, int, int, Path, Path]:
    name = FILENAME_RE.fullmatch(graph.name)
    if not name:
        raise ValueError(f"Invalid VBS filename: {graph}")
    ands, depth = stats(graph)
    if depth != int(name[2]):
        raise ValueError(f"VBS filename {graph} disagrees with ABC depth {depth}")
    benchmark = f"ex{name[1]}"
    truth = Path("contest/benchmarks/truth") / f"{benchmark}.truth"
    if not truth.is_file():
        raise FileNotFoundError(truth)
    return benchmark, depth, ands, graph, truth


def write_manifest() -> None:
    graphs = sorted(Path("vbs").glob("*.aig"))
    if len(graphs) != 2186:
        raise ValueError(f"Expected 2186 frozen VBS circuits, found {len(graphs)}")
    with ThreadPoolExecutor(max_workers=8) as executor:
        rows = list(executor.map(describe, graphs))
    for index in range(200, 300):
        points = [(depth, ands) for bench, depth, ands, *_ in rows if bench == f"ex{index}"]
        if not points or pareto_filter(points) != points:
            raise ValueError(f"VBS manifest has a missing or dominated point for ex{index}")
    with Path("vbs.tsv").open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(("benchmark", "depth", "ands", "graph", "truth"))
        writer.writerows(rows)


if __name__ == "__main__":
    write_manifest()
