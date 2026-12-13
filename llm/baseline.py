"""Fixed depth-constrained AIG flows with the explorer's engine-time accounting."""

import sys
import time
from pathlib import Path


METHODS = {
    "polish-b": (
        "resyn2rs -F 2",
        "resub -K 12 -N 2 -F 4",
        "rewrite -z",
        "refactor -z -N 12",
        "resub -K 10 -N 2 -F 2 -z",
    ),
    "resyn2rs": ("resyn2rs",),
    "kick3": ("kick3",),
}


def run_baseline(method, *, aig_repo, binary, graph, out, depth_limit,
                 engine_budget_ms, lock_path="/tmp/aig-ge-gpu.lock", timeout_s=180):
    """Repeat the chosen flow while its round-end area falls and the budget allows."""
    commands = METHODS[method]
    driver_dir = str(Path(aig_repo).resolve() / "tools" / "explore")
    if driver_dir not in sys.path:
        sys.path.insert(0, driver_dir)
    from aigdriver import Session, flow_script

    graph = str(Path(graph).resolve())
    out = Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    trace = out / "trace.jsonl"
    trace.write_text("")
    best_path = out / "best_state.aig"
    started = time.monotonic()
    n_commands = 0
    best_start_ms = best_end_ms = 0.0
    reason = error = None

    with Session(str(Path(binary).resolve()), graph, depth_cap=depth_limit,
                 trace_path=str(trace), lock_path=lock_path, timeout_s=timeout_s) as session:
        initial = session.input_stats
        if initial.depth > depth_limit:
            raise ValueError(f"input depth {initial.depth} exceeds cap {depth_limit}")
        best = initial
        session.checkpoint("best")
        while reason is None:
            start_ands = session.stats.ands
            for command in commands:
                # The explorer also checks before each command, so one command may straddle the cap.
                command_start_ms = session.engine_ms
                if command_start_ms >= engine_budget_ms:
                    reason = "engine_budget"
                    break
                reply, stats = session.run(command)
                n_commands += 1
                if not reply.ok:
                    reason, error = "command_error", f"{command}: {reply.error}"
                    break
                if stats.depth > depth_limit:
                    reason, error = "depth_violation", f"{command}: depth {stats.depth} > {depth_limit}"
                    break
                if session.engine_ms <= engine_budget_ms and (stats.ands, stats.depth) < (best.ands, best.depth):
                    best = stats
                    best_start_ms = command_start_ms
                    best_end_ms = session.engine_ms
                    session.checkpoint("best")
            if reason is None and session.stats.ands >= start_ands:
                reason = "converged"

        restored = session.restore("best")
        if (restored.ands, restored.depth) != (best.ands, best.depth):
            raise RuntimeError("baseline checkpoint stats differ from the recorded best")
        temporary = best_path.with_suffix(".tmp.aig")
        session.write(str(temporary))
        temporary.replace(best_path)
        flow = list(session.flow)
        engine_ms = session.engine_ms

    (out / "best_flow.aigs").write_text("".join(f"{command}\n" for command in flow))
    (out / "replay.aigs").write_text(flow_script(graph, flow))
    return {
        "ands": best.ands,
        "depth": best.depth,
        "input_ands": initial.ands,
        "input_depth": initial.depth,
        "path": str(best_path),
        "engine_ms": round(engine_ms, 3),
        "engine_ms_before_best": round(best_start_ms, 3),
        "engine_ms_at_best": round(best_end_ms, 3),
        "best_within_budget": best_end_ms <= engine_budget_ms,
        "commands": n_commands,
        "reason": reason,
        "error": error,
        "wall_s": round(time.monotonic() - started, 3),
    }
