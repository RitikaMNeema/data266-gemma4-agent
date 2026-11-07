# Phase 2 — Multi-agent v1

**Built by / owner:** Rajesh Paruchuri  
**Kaggle upload / dry-run runner:** Sneha Singh *(Rajesh had an account/access issue, so Sneha runs and uploads on Kaggle.)*

Two-agent pipeline: read-only analyzer diagnoses the bug; coder implements the fix.

## Architecture (this folder’s design lever)

- **Analyzer** (`sub_agents/code_analyzer.yaml`) — read-only: `read_file`, `search_similar_code`, `get_code_neighbors`, `get_code_subgraph`. No shell. No edit. No submit. Returns LOCATION + ROOT CAUSE + FIX PLAN.
- **Coder** (`agent.yaml`) — calls analyzer once, then edits + tests + submits. Tools: `run_command`, `read_file`, `edit_file`, `get_status`, `submit_patch`. No `write_file`.
- **Budget** — 6 min / 30 calls / thinking 512 (dry-run notebook may override).
- **Not this architecture:** 4-file HARD STOP / Path C cookbooks belong on `phase2_fast_v5` / `phase2_retrieval_v2`, not here.

## Status

Architecture cleaned (role split only). Dry-run in progress — not yet submitted to LB.

## Next step

Run dry-run on Kaggle (`SUBMISSION = 'phase2_multagent_v1'` / `phase2_multagent_v1b`). Upload zip only if dry-run ≥ 4/5. Zip/upload under Sneha’s Kaggle account.
