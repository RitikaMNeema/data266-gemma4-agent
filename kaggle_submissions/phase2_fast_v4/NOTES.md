# Phase 2 — fast_v4

Promoted from local dry-run `phase2_fast_v10` after the Phase-2 env fix.

## Dry-run (5 fixed fastapi tasks)
- Gold controls: resolve with reference patches; empty patch fails as expected.
- Agent: **3/5 PASS**, **5/5 clean** (no scratch pollution).
- PASS: `fastapi_11194`, `fastapi_13537`, `fastapi_14303`
- FAIL: `fastapi_14186` (session timeout), `fastapi_14371` (wrong edit)

## Agent changes vs fast_v3
- Dropped `write_file` (stops `repro.py` pollution via `git add -N`).
- Harness-aligned prompt (hidden F2P tests, `/tmp` scratch only, submit last).
- Near-miss repair patterns (File/Form order, field_aliases, multi-value extras).
- Sampling: thinking 512, `max_output_tokens` 8192; eval still 6 min / 30 calls.

## Dry-run notebook note
Local `subprocess` verify needs `dirty_equals` + Starlette **0.x** injected into the sandbox venv (host Starlette 1.x breaks old FastAPI). That is notebook-only; LB Docker already has a correct env. See `notebooks/group4_kaggle_5task_dryrun.ipynb`.
