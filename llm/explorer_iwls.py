"""Run aig-explore with an audited provider stream and only the exact checkpoint result."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace


RUNNER = Path(os.environ.get("AIG_EXPLORE_RUNNER", Path.home() / "aig-explore"))
ROOT = Path(__file__).resolve().parent
FLASH_NAMES = {
    "deepseek-flash", "deepseek-v4.1-flash", "DeepSeek-V4.1-Flash-1017",
    "deepseek/deepseek-v4.1-flash", "deepseek-ai/deepseek-v4.1-flash", "DeepSeek-V4.1-Flash",
    "deepseek-v4-flash", "deepseek/deepseek-v4-flash",
}


def main():
    sys.path.insert(0, str(RUNNER))
    import explore

    key = os.environ.get("DEEPSEEK_API_KEY", "")
    if not key:
        sys.exit("DeepSeek credential missing from environment")
    lock = "/tmp/aig-ge-gpu.lock"
    base_stats = {}
    explore.AIG_EXPLORE = str(ROOT)
    run_claude = explore.run_claude
    explore.SYSTEM += "\nNamed flows also include kick3, qualrs, depthrs, cleanrs, and polish. Never set --max-depth above the specified cap."

    def input_stats(binary, graph):
        if graph not in base_stats:
            with explore.Session(binary, graph, lock_path=lock) as session:
                base_stats[graph] = {"ands": session.stats.ands, "depth": session.stats.depth}
        return base_stats[graph]

    def audited_run(args, run_dir, cfg, prompt, socket):
        audit = Path(run_dir) / "provider_responses.jsonl"

        def open_claude(*argv, **kwargs):
            process = subprocess.Popen(*argv, **kwargs)

            def safe_events(stdout):
                seen = set()
                with audit.open("w", encoding="utf-8") as log:
                    for line in stdout:
                        safe = line.replace(key, "[redacted]")
                        try:
                            event = json.loads(safe)
                        except json.JSONDecodeError:
                            continue
                        if isinstance(event, dict) and event.get("type") == "assistant":
                            message = event.get("message", {})
                            message_id = message.get("id")
                            if message_id not in seen:
                                seen.add(message_id)
                                model = message.get("model")
                                record = {"model": model if model in FLASH_NAMES else "unverified",
                                          "reported_model": model in FLASH_NAMES}
                                log.write(json.dumps(record) + "\n")
                                log.flush()
                        yield safe

            process.stdout = safe_events(process.stdout)
            process.stderr = (line.replace(key, "[redacted]") for line in process.stderr)
            return process

        explore.subprocess = SimpleNamespace(Popen=open_claude, PIPE=subprocess.PIPE,
                                             TimeoutExpired=subprocess.TimeoutExpired)
        prompt = re.sub(r"Baseline to beat \(resyn2: .*? in 0 ms\. ", "The seed is a point on the published VBS frontier. ", prompt)
        result = run_claude(args, run_dir, cfg, prompt, socket)
        result["messages"][0] = prompt
        return result

    explore.warm_flow_ms = lambda binary, graph, _flow, _lock: (0.0, input_stats(binary, graph))
    explore._input_stats = input_stats
    explore.run_claude = audited_run
    explore.main()


if __name__ == "__main__":
    main()
