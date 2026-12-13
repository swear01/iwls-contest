"""Run AIG's MCP server with an engine-time cutoff for eligible best states."""

import json
import os
import sys
from dataclasses import replace
from pathlib import Path


if __name__ == "__main__":
    for key in ("DEEPSEEK_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_API_KEY"):
        os.environ.pop(key, None)
    sys.path[0] = str(Path(os.environ["AIG_REPO"]) / "tools" / "explore")
    from aigdriver import Session
    import mcp_server

    budget = json.loads(Path(sys.argv[1]).read_text())["engine_budget_ms"]
    run = Session.run
    write = mcp_server.Explorer.write

    def run_with_cutoff(self, command):
        reply, state = run(self, command)
        if reply.ok and self.engine_ms > budget:
            reply = replace(reply, ok=False, error="engine-time cap crossed; state excluded from best")
        return reply, state

    Session.run = run_with_cutoff

    def write_aux(self, name):
        if name == "best_state":
            raise ValueError("best_state is reserved for the automatically saved checkpoint")
        return write(self, name)

    mcp_server.Explorer.write = write_aux
    mcp_server.main()
