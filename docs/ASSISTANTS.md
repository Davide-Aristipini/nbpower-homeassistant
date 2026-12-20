# Codex CLI and Claude Code

The optional MCP server exposes one local calculation, `preview_charging_budget`. It imports the same `PowerBudget` used by Home Assistant and talks over standard input/output. It has no charging commands or network listener. Use synthetic values in prompts.

## Setup from a clone

Use Python 3.13. In the repository root:

```sh
python -m venv .venv
```

Linux or macOS:

```sh
.venv/bin/python -m pip install -r tools/requirements.txt
.venv/bin/python integration_tests/mcp_stdio.py
codex mcp add nbpower -- "$PWD/.venv/bin/python" "$PWD/tools/assistant.py"
claude mcp add --transport stdio nbpower -- "$PWD/.venv/bin/python" "$PWD/tools/assistant.py"
```

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip install -r tools/requirements.txt
.\.venv\Scripts\python.exe integration_tests/mcp_stdio.py
codex mcp add nbpower -- "$PWD\.venv\Scripts\python.exe" "$PWD\tools\assistant.py"
claude mcp add --transport stdio nbpower -- "$PWD\.venv\Scripts\python.exe" "$PWD\tools\assistant.py"
```

Run the registration line for each client you use. Keep the clone in its original location. Check `codex mcp list` or `claude mcp list`, then open a fresh session. To remove the registration, use `codex mcp remove nbpower` or `claude mcp remove nbpower`.

## Example

> Call `preview_charging_budget` with house_w=8000, ev_w=2000, grid_w=8000, pv_w=0, battery_w=0. Why is the current zero? Compare with grid_limit_w=9000.

The first calculation returns `house_load_limit`: other loads are 6,000 W, above the 5,700 W allowance. House power includes the EV. Positive grid power means import; positive battery power means discharge. Optional limits default to 6,000 W grid and 2,000 W battery. The tool assumes a 300 W reserve, 5 kW software cap, 19.5 A ceiling, 253 V envelope and zero losses.

Results describe a single example snapshot. They do not measure energy use, confirm device state or determine the safe rating of an installation.
