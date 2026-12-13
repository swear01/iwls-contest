#!/usr/bin/env python3
"""Generate verified IWLS seeds from truth-table summaries through DeepSeek."""

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import random
import re
import subprocess
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


SYSTEM = """Infer and synthesize an exact combinational function for an IWLS truth
table from its observed behavior. Optimize two-input AND count and logic depth.
Write Verilog-2005 for Yosys, with one top module named seed and unsigned
packed ports input [N-1:0] x, output [M-1:0] y. x[0] is the input LSB and
y[0] the output LSB. Use explicit widths and signed casts where needed.
You have no tools. No external files, includes, system tasks, delays, latches,
real types, or simulation-only constructs. Treat the samples as evidence, not
the full truth table. Return JSON with a short "hypothesis" and a "designs"
array of up to two objects with "name" and "verilog" strings. When an exact
formula is plausible, give the simplest low-area architecture and optionally
a structurally different candidate for the depth/area tradeoff. Be specific
about IEEE rounding, unusual inputs, and bit ordering when applicable.
If you cannot infer a plausible function, give an empty designs array."""

PLAIN_SYSTEM = """Infer an exact, purely combinational Boolean function from the
measurements. Optimize its two-input AND count and logic depth. Give one
sentence of hypothesis, then one or two fenced Verilog-2005 circuits. Each
must declare top module seed(input [N-1:0] x, output [M-1:0] y), with the
stated widths and x[0], y[0] the LSBs. Return no extra analysis. Use explicit
widths, synthesizable operators, and signed casts. No file access, simulation
tasks, or real values. Every benchmark is combinational. Give a single short
hypothesis with no code if you cannot infer a plausible implementation."""


def family_context(bench, n, values):
    index = int(bench[2:])
    if index >= 280:
        return "Family hint: structured bit-level logic (not necessarily an arithmetic function)."
    if index >= 255:
        half = n // 2
        mask = (1 << half) - 1
        probes = [(a, b) for a, b in [(2, 3), (4, 5), (7, 7), (7, 2), (2, 7),
                                     (mask, 3), (3, mask), (mask, mask), (mask, 0)]
                  if max(a, b) <= mask]
        examples = [(a, b, values[a | (b << half)]) for a, b in probes]
        return ("Family hint: integer arithmetic (multiply, divide, square or integer square root). "
                "Extra examples in decimal, as [low half, high half, output unsigned]: "
                + json.dumps(examples))
    if index >= 240:
        return "Family hint: FP16/BF16 to FP8 conversion or FP8 addition."
    return "Family hint: IEEE FP16 unary math. Pay special attention to sign, NaNs and subnormals."


def parse_completion(content, plain=False):
    if plain:
        designs = re.findall(r"```(?:verilog|systemverilog)?\s*\n(.*?)```", content, re.S | re.I)
        if not designs:
            designs = re.findall(r"\bmodule\s+seed\b.*?\bendmodule\b", content, re.S)
        return {"hypothesis": content.split("```")[0].strip(),
                "designs": [{"name": f"rtl-{i}", "verilog": design}
                            for i, design in enumerate(designs, 1)]}
    return json.loads(content, strict=False)


def truth_data(path):
    # ABC -xf prints rows in MSB-to-LSB order and visits outputs LSB first.
    rows = path.read_text().split()
    size = len(rows[0])
    n = size.bit_length() - 1
    if 2**n != size or any(len(row) != size for row in rows):
        raise ValueError(f"unexpected truth table shape in {path}")
    outputs = [int(row, 2) for row in rows]
    values = [0] * size
    for bit, row in enumerate(rows):
        for i, value in enumerate(reversed(row)):
            values[i] |= (value == "1") << bit
    return n, outputs, values


def summarize(n, outputs, values):
    size = len(values)
    limit = size - 1
    mask = (1 << size) - 1
    low_masks = [
        mask // ((1 << (1 << bit)) + 1)
        for bit in range(n)
    ]
    features = []
    for i, column in enumerate(outputs):
        support = []
        unate = {}
        for bit, low in enumerate(low_masks):
            f0, f1 = column & low, (column >> (1 << bit)) & low
            up, down = f1 & ~f0, f0 & ~f1
            if up or down:
                support.append(bit)
                if not (up and down):
                    unate[bit] = "+" if up else "-"
        relation = []
        for bit, low in enumerate(low_masks):
            if column == mask ^ low:
                relation.append(f"x[{bit}]")
            if column == low:
                relation.append(f"~x[{bit}]")
        if column in (0, mask):
            relation.append(str(int(column == mask)))
        features.append([i, support, unate, column.bit_count(), relation])

    selected = {0, 1, 2, 3, limit, limit - 1, limit // 2, (limit + 1) // 2}
    selected.update(1 << b for b in range(n))
    selected.update(limit ^ (1 << b) for b in range(n))
    if n % 2 == 0:
        half = n // 2
        h = (1 << half) - 1
        words = {0, 1, 2, 3, h // 2, (h + 1) // 2, h - 1, h}
        selected.update((a << half) | b for a in words for b in words)
        symmetric = sum(
            y != values[((x & h) << half) | (x >> half)]
            for x, y in enumerate(values)
        )
    else:
        symmetric = None
    if n == 16:
        # Probe boundaries and signs in both FP16 and BF16 encodings.
        for bias, frac in [(15, 10), (127, 7)]:
            for exp in [0, 1, bias - 2, bias - 1, bias, bias + 1, bias + 2, 2*bias, 2*bias+1]:
                for mantissa in [0, 1, (1 << frac)//2, (1 << frac)-1]:
                    x = (exp << frac) | mantissa
                    selected.update([x, x | (1 << 15)])
    selected.update(random.Random(91).sample(range(size), min(48, size)))
    inp, out = math.ceil(n/4), math.ceil(len(outputs)/4)
    return {
        "input_bits": n,
        "output_bits": len(outputs),
        "truth_rows": size,
        "output_features_columns": ["bit", "support", "unate", "ones", "literal"],
        "output_features": features,
        "half_swap_mismatches": symmetric,
        "hex_samples": " ".join(f"{x:0{inp}x}:{values[x]:0{out}x}" for x in sorted(selected)),
    }


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def local(command, timeout):
    env = {name: value for name, value in os.environ.items() if name != "DEEPSEEK_API_KEY"}
    try:
        process = subprocess.run(command, env=env, timeout=timeout, text=True,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return process.returncode, process.stdout
    except subprocess.TimeoutExpired:
        return 124, f"timed out after {timeout}s\n"


def complete(args, token, prompt, tag, directory):
    request_body = {
        "model": args.model,
        "messages": [{"role": "system", "content": PLAIN_SYSTEM if args.plain else SYSTEM},
                     {"role": "user", "content": prompt}],
        "reasoning_effort": args.effort,
        "max_tokens": args.max_tokens,
    }
    if not args.plain:
        request_body["response_format"] = {"type": "json_object"}
    if args.effort == "none":
        request_body["thinking"] = {"type": "disabled"}
    write_json(directory / f"{tag}.request.json", request_body)
    request = Request(
        args.base_url.rstrip("/") + "/chat/completions",
        json.dumps(request_body).encode(),
        {"Authorization": f"Bearer {token}", "Content-Type": "application/json",
         "x-opencode-session": f"iwls-seed-{tag}"},
    )
    started = datetime.now(timezone.utc)
    start = time.perf_counter()
    meta = {"started_utc": started.isoformat(), "tag": tag,
            "endpoint": args.base_url, "requested_model": args.model}
    designs = []
    try:
        with urlopen(request, timeout=args.api_timeout) as response:
            data = json.load(response)
        model = data["model"]
        usage = data.get("usage") or {}
        choice = data["choices"][0]
        meta.update(model=model, usage=usage, finish_reason=choice["finish_reason"])
        if "deepseek" not in model.lower():
            raise ValueError("unexpected provider")
        content = choice["message"].get("content") or ""
        if token in content:
            raise ValueError("credential matched completion, discarded")
        (directory / f"{tag}.response.txt").write_text(content)
        result = parse_completion(content, args.plain)
        meta["hypothesis"] = str(result.get("hypothesis", ""))[:1200]
        designs = result["designs"][:2]
    except HTTPError as error:
        meta["error"] = f"HTTP {error.code}"
    except (URLError, TimeoutError, ValueError, KeyError, TypeError, IndexError) as error:
        meta["error"] = type(error).__name__
    meta["api_seconds"] = round(time.perf_counter() - start, 3)
    write_json(directory / f"{tag}.api.json", meta)
    return designs, meta


def check_design(directory, tag, design, truth):
    row = {"tag": tag, "name": str(design.get("name", ""))[:80], "status": "format_error"}
    verilog = design.get("verilog")
    if isinstance(verilog, str) and "\n" not in verilog:
        verilog = verilog.replace("\\n", "\n")
    # Permit common casts and static generate-loop constants.
    if not isinstance(verilog, str) or re.search(r"[\x00`]|\$(?!(?:signed|unsigned|clog2)\b)", verilog):
        return row, "Invalid Verilog text or unsupported directive/system task."
    source = directory / f"{tag}.v"
    aig = directory / f"{tag}.aig"
    if aig.exists():
        aig.unlink()
    source.write_text(verilog + "\n")
    start = time.perf_counter()
    code, output = local(
        ["yosys", "-Qq", "-p", f'read_verilog "{source}"; synth -top seed -flatten; '
         f'aigmap; opt_clean; write_aiger -symbols "{aig}"'], 35)
    row["synth_seconds"] = round(time.perf_counter() - start, 3)
    (directory / f"{tag}.yosys.log").write_text(output)
    if code or not aig.is_file():
        row["status"] = "yosys_timeout" if code == 124 else "yosys_failed"
        return row, output[-800:]

    code, output = local(
        ["/usr/local/bin/abc", "-q", f"read_truth -xf {truth}; st; &get; &cec -t {aig}"], 90)
    (directory / f"{tag}.cec.log").write_text(output)
    if code or "Networks are equivalent" not in output:
        row["status"] = "not_equivalent" if "Networks are NOT equivalent" in output else "cec_unverified"
        return row, output[-1100:]
    code, output = local(["/usr/local/bin/abc", "-q", f"read_aiger {aig}; print_stats"], 15)
    area = re.search(r"\band\s*=\s*(\d+)", output)
    depth = re.search(r"\blev\s*=\s*(\d+)", output)
    if code or not area or not depth:
        row["status"] = "stats_failed"
        return row, output[-500:]
    row.update(status="equivalent", depth=int(depth[1]), ands=int(area[1]), file=str(aig))
    return row, f"Equivalent, area {area[1]}, depth {depth[1]}."


def benchmark(args, token, bench):
    truth = args.truth / f"{bench}.truth"
    directory = args.out / bench
    directory.mkdir(parents=True, exist_ok=True)
    n, outputs, values = truth_data(truth)
    features = summarize(n, outputs, values)
    write_json(directory / "features.json", features)
    observations = "Each sample below is hexadecimal INPUT:OUTPUT.\n" + json.dumps(features)
    if args.family_hints:
        observations = family_context(bench, n, values) + "\n" + observations
    if args.extra:
        observations = (args.extra / f"{bench}.txt").read_text() + "\n" + observations
    prompt = observations
    attempts, usage = [], []
    for round_no in range(1, args.rounds + 1):
        tag = f"{bench}-r{round_no}"
        designs, meta = complete(args, token, prompt, tag, directory)
        usage.append(meta)
        feedback = []
        for i, design in enumerate(designs):
            if not isinstance(design, dict):
                continue
            row, detail = check_design(directory, f"{tag}-{i+1}", design, truth)
            row["bench"] = bench
            row["api_seconds"] = meta["api_seconds"]
            attempts.append(row)
            feedback.append({"design": design, "verifier": detail})
        if any(row["status"] == "equivalent" for row in attempts) or meta.get("error") in ("HTTP 401", "HTTP 403"):
            break
        prompt = (observations
                  + "\nPrior hypothesis: " + meta.get("hypothesis", "")
                  + "\nPrevious verifier feedback, with input a and the expected (ex) "
                    "and observed output words from ABC when available:\n"
                  + json.dumps(feedback)
                  + "\nReconsider the function and fix it. If there is no evidence for an exact "
                    "design, return no code.")
    print(bench, [row["status"] for row in attempts], [row.get("error") for row in usage],
          flush=True)
    write_json(directory / "attempts.json", attempts)
    return attempts, usage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--truth", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--base-url", default="https://api.deepseek.com")
    parser.add_argument("--model", default="deepseek-flash")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--api-timeout", type=int, default=65)
    parser.add_argument("--max-tokens", type=int, default=4600)
    parser.add_argument("--effort", default="low")
    parser.add_argument("--plain", action="store_true")
    parser.add_argument("--family-hints", action="store_true")
    parser.add_argument("--extra", type=Path, help="directory of numeric observations named BENCH.txt")
    parser.add_argument("benches", nargs="+")
    args = parser.parse_args()
    token = os.environ["DEEPSEEK_API_KEY"]
    args.out.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda bench: benchmark(args, token, bench), args.benches))
    points = []
    for attempts, _ in results:
        for row in attempts:
            if row["status"] == "equivalent":
                points.append({
                    "bench": row["bench"], "src": row["tag"], "depth": row["depth"],
                    "ands": row["ands"], "file": row["file"],
                    "seconds": round(row["api_seconds"] + row["synth_seconds"], 3),
                })
    with (args.out / "points.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, ["bench", "src", "depth", "ands", "file", "seconds"], delimiter="\t")
        writer.writeheader()
        writer.writerows(points)
    write_json(args.out / "summary.json", {
        "wall_seconds": round(time.perf_counter() - start, 3),
        "attempts": [row for attempts, _ in results for row in attempts],
        "requests": [row for _, usage in results for row in usage],
    })


if __name__ == "__main__":
    main()
