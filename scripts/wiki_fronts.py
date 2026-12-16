"""Render a 5 x 20 front overview and ten drill-down pages for the GitHub Wiki.

Use the matching checked-out report and round TSVs. Output goes to a staging
directory so the Wiki's Home, Results, and other hand-edited pages are untouched.
"""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean

from matplotlib.figure import Figure
from matplotlib.ticker import NullLocator

LADDER = Path(__file__).resolve().parents[1] / "ladder"
INK, VBS, OURS = "#162d43", "#c03527", "#154eac"
NAMES = {"ningbo": "Ningbo", "freiburg": "Freiburg", "ours": "我方"}


def read_rows(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter="\t")


def load(folder):
    front = defaultdict(list)
    # A pilot front can extend the published snapshot without replacing it.
    trial = (folder / "final.tsv").is_file()
    updates = (
        {
            (r["bench"], int(r["L"])): int(r["final"])
            for r in read_rows(folder / "changes.tsv")
        }
        if trial
        else {}
    )
    for r in read_rows(folder / "final.tsv" if trial else LADDER / "FRONTS.tsv"):
        front[r["bench"]].append((int(r["depth"]), int(r["ands"])))
    points = defaultdict(list)
    for line in (LADDER / "report/point_ratio.dat").read_text().splitlines():
        ref, area, _, b, cap = line.split()
        limit = int(cap)
        size, depth = min((a, d) for d, a in front[b] if d <= limit)
        if size != updates.pop((b, limit), int(area)):
            raise ValueError(f"{b} L{cap} disagrees with the expected area")
        points[b].append((limit, int(ref), size, depth))
    if updates:
        raise ValueError("changes include unknown fixed depths")
    fixed = {
        r["bench"]: float(r["final" if trial else "after"])
        for r in read_rows(folder / ("scores.tsv" if trial else "benchmarks.tsv"))
    }
    teams = {
        r["bench"]: {
            k: float(v)
            for k, v in r.items()
            if k not in ("snapshot", "bench", "vbs_depths")
        }
        for r in read_rows(folder / "joined.tsv")
        if not trial or r["snapshot"] == "final.tsv"
    }
    if not (
        points.keys()
        == teams.keys()
        == fixed.keys()
        == {f"ex{i}" for i in range(200, 300)}
    ):
        raise ValueError("expected ex200 through ex299 in all reports")
    counts = {}
    for line in (LADDER / "report/bench_scores.dat").read_text().splitlines():
        _, _, covered, _, total, b, _ = line.split()
        counts[b] = (int(covered), int(total))
    for b, rows in points.items():
        rows.sort()
        if counts[b] != (len(rows), len(rows)) or len({r[0] for r in rows}) != len(
            rows
        ):
            raise ValueError(f"{b} requires one result per frozen depth")
        if abs(mean(credit(v, a) for _, v, a, _ in rows) - fixed[b]) > 1e-5:
            raise ValueError(f"{b} does not match the selected round")
    return points, teams


def credit(v, a):
    return min(100, 100 * v // a)


def plot(ax, b, rows, scores, detail=False):
    x, ref, area, _ = zip(*rows)
    lo, hi = min(ref + area), max(ref + area)
    ratio = mean(min(2, v / a) for v, a in zip(ref, area))
    behind = scores["ours"] < scores["nup"]
    ax.set_yscale("log")
    ax.set_xlim(x[0] - 0.04 * (x[-1] - x[0]), x[-1] + 0.04 * (x[-1] - x[0]))
    ax.margins(y=0.11)
    # Mark both endpoints, including the last change on two-target benchmarks.
    for values, color, style, name in [
        (ref, VBS, "-", "VBS"),
        (area, OURS, "--", "Ours"),
    ]:
        ax.step(x, values, where="post", lw=1.8, color=color, ls=style, label=name)
        ax.plot([x[0], x[-1]], [values[0], values[-1]], "o", color=color, ms=3.6)
    ax.set_yticks([lo, hi], [f"{lo:,}", f"{hi:,}"])
    ax.yaxis.set_minor_locator(NullLocator())
    count = min(len(x), 7 if detail else 3)
    ticks = [x[0] + round(i * (x[-1] - x[0]) / (count - 1)) for i in range(count)]
    ax.set_xticks(x if detail and x[-1] - x[0] <= 10 else ticks)
    ax.tick_params(length=0, pad=4, labelsize=10, colors="#394f63")
    ax.grid(axis="x", color="#e1e7ec", lw=0.6)
    for side in ax.spines.values():
        side.set_color(VBS if behind else "#a4b2c0")
        side.set_linewidth(1.25 if behind else 0.7)
    ax.set_title(
        f"{b}   {ratio:.2f}   [{len(rows)}/{len(rows)}]",
        color=VBS if behind else INK,
        fontsize=13,
        fontweight="bold",
        loc="left" if detail else "center",
        pad=7,
    )
    if detail:
        ax.set_xlabel("Depth limit", color=INK)
        ax.set_ylabel("AND gates (log)", color=INK)
        ax.legend(
            loc="lower right",
            bbox_to_anchor=(1, 1),
            borderaxespad=0,
            frameon=False,
            ncol=2,
        )


def link(i):
    return f"[ex{i}](Fronts-{i // 10 * 10}#ex{i})"


def section(i, rows, scores):
    best = max(scores.values())
    names = "、".join(NAMES.get(k, k.upper()) for k, s in scores.items() if s == best)
    rank = 1 + sum(s > scores["ours"] for s in scores.values())
    fixed = mean(credit(v, a) for _, v, a, _ in rows)
    nav = [link(j) for j in (i - 1, i + 1) if 200 <= j < 300]
    lines = [
        f"## ex{i}",
        "",
        (
            f"固定 **{fixed:.2f}**　模擬 **{scores['ours']:.2f}**（第 {rank} 名）"
            f"　NUP {scores['nup']:.2f}　第一名 {names} {best:.2f}"
        ),
        "",
        f"![ex{i} 深度與面積](images/fronts/ex{i}.png)",
        "",
        "<details>",
        f"<summary>展開 {len(rows)} 個固定深度的 AND 數與分數</summary>",
        "",
        "| 上限 | 凍結 VBS | 我方 | 實際深度 | AND 差額 | 固定分 |",
        "|---:|---:|---:|---:|---:|---:|",
    ]
    lines.extend(
        f"| {cap} | {v:,} | {a:,} | {depth} | {a - v:+,} | {credit(v, a)} |"
        for cap, v, a, depth in rows
    )
    lines.extend(["", "</details>", "", " · ".join(["[回全圖](Home)", *nav]), ""])
    return "\n".join(lines)


def render(folder, dest):
    points, teams = load(folder)
    images = dest / "images" / "fronts"
    images.mkdir(parents=True, exist_ok=True)
    grid = Figure(figsize=(22, 51))
    axes = grid.subplots(20, 5).flat
    grid.subplots_adjust(
        left=0.038, right=0.994, top=0.993, bottom=0.009, wspace=0.26, hspace=0.43
    )
    for start in range(200, 300, 10):
        page = [
            f"# ex{start}–{start + 9} 深度與面積",
            "",
            " · ".join(link(j) for j in range(start, start + 10)),
            "",
            (
                "紅實線為凍結 VBS，藍虛線為我方。每一階取上限內最少的 AND。"
                "紅框代表該題模擬分低於 NUP。圖名依序列題號、各目標 min(2, VBS / 我方面積) 的平均值和覆蓋數。"
                "表內差額用我方減去基準，負值代表我方較小。"
            ),
            "",
        ]
        for i in range(start, start + 10):
            b = f"ex{i}"
            plot(axes[i - 200], b, points[b], teams[b])
            fig = Figure(figsize=(8, 3.35), layout="constrained")
            plot(fig.subplots(), b, points[b], teams[b], detail=True)
            fig.savefig(images / f"{b}.png", dpi=145)
            page.append(section(i, points[b], teams[b]))
        (dest / f"Fronts-{start}.md").write_text("\n".join(page))
    grid.savefig(dest / "images/fronts-index.png", dpi=150)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("round_dir", type=Path, help="for example ladder/seed14")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    render(args.round_dir, args.out)
