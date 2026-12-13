# LLM experiments (2026)

Scripts from the DeepSeek experiments (`experiments/2026-llm-polish`, `experiments/2026-seed`).

| Script | Role |
|---|---|
| `explorer_iwls.py`, `mcp_server.py` | LLM flow explorer over the AIG engine |
| `experiment.py` | Batch runner with budget and cost audit |
| `deepseek_seed.py`, `rtlrex.py` | LLM-written RTL seeds |
| `contest_io.py`, `score_run.py`, `baseline.py` | Helpers |

Configuration comes only from the environment or flags:

| Variable | Meaning |
|---|---|
| `DEEPSEEK_API_KEY` | API key (never commit it) |
| `DEEPSEEK_ANTHROPIC_BASE_URL` / `DEEPSEEK_GATEWAY_URL` | Endpoint override |
| `AIG_REPO` | Checkout of the AIG repo (for `tools/explore`) |
| `AIG_BIN` | `aig` binary |

These scripts are kept as they were run.  Some still assume the experiment directory layout
they ran in.
