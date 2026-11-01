# Phase 2 — fast_v4

**Today’s LB zip (Nov 1).** Dry-run: gold controls OK; **3/5 PASS**, **5/5 clean**.

## Agent
- No `write_file` (blocks scratch pollution via `git add -N`)
- Harness-aligned prompt + near-miss repair patterns (File/Form, aliases, may_v1)
- Sampling: think 512 / out 8192; eval 6 min / 30 calls

## Dry-run results (5 fastapi tasks)
PASS: `11194`, `13537`, `14303`  
FAIL: `14186` (timeout / multi-file may_v1), `14371` (incomplete multi-file aliases)

## Note
Phase-2 subprocess env fix lives in `notebooks/group4_kaggle_5task_dryrun.ipynb` only (not in this zip). LB Docker already has a correct env.
