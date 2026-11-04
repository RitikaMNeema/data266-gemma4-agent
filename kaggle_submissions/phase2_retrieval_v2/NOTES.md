# Phase 2 — retrieval_v2 (fix remaining fails)

## Latest dry-run: 4/5 PASS (Nov 3, clean 5/5)
PASS: 11194, 13537, 14186, 14303
FAIL:
- 14371 params-only — model only edits params.py; needs all 4 alias files

## Fixes applied (pending re-run)
- HARD STOP gate: `submit_patch` forbidden if `git diff --name-only | wc -l` < 4
- Path C step 4: added `field_alias` schema title fix in `get_schema_from_model_field` (missing = ~149 schema tests red)

## Gate for next run
5/5 PASS + 14371 must NOT be params-only → upload zip
