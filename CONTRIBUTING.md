# Contributing to agent-ops-mini

Thanks for helping improve this project. It is a small, CPU-only, offline project, so contributions that keep it simple and honest are the most welcome.

## Setup

```bash
git clone https://github.com/Xylos-Labs/agent-ops-mini.git
cd agent-ops-mini
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

No server, API key, or GPU is needed.

## Workflow

1. Fork the repo and create a branch from `main` (for example `fix/short-description`).
2. Make one focused change per pull request.
3. Run the checks before opening the PR:

   ```bash
   python -m pytest -q
   ```

4. Open the PR against `main`. Describe what changed, why, and the measured results.

## Rules

- Keep it offline and dependency-free: no new runtime dependency without a clear reason.
- Never report a result you did not measure by running the code.
- Add or update tests for every behaviour change. The suite must stay green.
- Keep functions small and pure where possible; put I/O at the edges (CLI, store).
- The built-in price table is a snapshot of public list prices: update it with a source when prices change, and keep unknown models costing 0.00 with `price_unknown: true`.

## Code of conduct

Be kind and direct.
