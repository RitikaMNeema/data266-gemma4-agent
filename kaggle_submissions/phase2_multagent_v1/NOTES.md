# Phase 2 — Multi-agent v1

Two-agent pipeline: read-only analyzer diagnoses the bug; coder implements the fix.

## Architecture

- **Analyzer** (`sub_agents/code_analyzer.yaml`) — read-only: `read_file`, `search_similar_code`, `get_code_neighbors`, `get_code_subgraph`. No shell. Returns LOCATION + ROOT CAUSE + FIX PLAN.
- **Coder** (`agent.yaml`) — calls analyzer once, then edits + tests + submits. Tools: `run_command`, `read_file`, `edit_file`, `get_status`, `submit_patch`. No `write_file`.
- **Budget** — 6 min / 30 calls / thinking 512 (same as fast_v3/v4).
- **HARD STOP gate** — `submit_patch` blocked if `git diff --name-only | wc -l` < 4.

## Status

Architecture complete. Dry-run pending — not yet submitted to LB.

## Next step

Run dry-run: open `notebooks/group4_kaggle_5task_dryrun.ipynb`, set `SUBMISSION = 'phase2_multagent_v1'` in Cell 1, run on Kaggle. Upload zip only if dry-run ≥ 4/5.
