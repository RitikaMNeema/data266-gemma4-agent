# Phase 2 — fast_v5 (FROZEN final zip)

## LB zip (what to upload)
`Downloads/submission.zip` (= `phase2_fast_v5.zip`)
Contains: `agent.yaml`, `prompts/system.md`, `eval_config.yaml` (**6 min / 32 calls**), `configs/sampling.yaml` (**think 256**), `NOTES.md`.

## Levers vs v4 (0.13)
- Hard 4-file alias Path C + correct `validation_alias → None`
- **`field_alias` in `get_schema_from_model_field`** (schema titles)
- Path A / may_v1 cookbooks; no graph tools; no `write_file`
- 32 tool calls (was 30)

## Dry-run status at freeze
Best local: often **4/5**. `14371` never fully PASSed (last: 4 files + None props, missing field_alias in the *run*; prompt now includes it). GPU quota blocked a v5g confirm run.

## Upload advice
- Prefer one dry-run after GPU quota resets, then upload if `14371` PASS.
- If uploading blind: accept risk of another ~0.13; still a real prompt upgrade vs v4.
- Do **not** resubmit v3/v4. Next strategy after this score: multi-agent or retrieval only if score stays ≤0.13.
