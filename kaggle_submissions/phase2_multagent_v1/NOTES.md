# phase2_multagent_v1 — LB zip (Sneha · Nov 6)

## Status
- **Submitted** Nov 6 (Sneha). Kaggle score **pending**.
- Upload file: `Downloads/submission.zip` (same bytes as `kaggle_submissions/phase2_multagent_v1.zip`).
- Upload comment: `phase2_multagent_v1 — Sneha. Single coder (no analyzer). LB-safe: fast_v4 alias+may_v1 checklists; agent.yaml at zip root. Dry-run inject not included.`

## What’s in the zip (required)
```
agent.yaml
eval_config.yaml
prompts/system.md
configs/sampling.yaml
```
`agent.yaml` must be at **archive root** (do not nest `phase2_multagent_v1/`).

## What’s NOT in the zip
- `patches/` (notebook AUTO-APPLY only — does not run on LB)
- `test_deps_wheels/`
- `sub_agents/` / analyzer (removed to avoid context blow-ups)
- `NOTES.md`

## Dry-run (local evidence only)
| Notebook | Result |
|---|---|
| v1g | **4/5** (14186 fail) |
| v1h | **3/5** (AUTO-APPLY abort) |

**Dry-run ≠ LB.** Notebook gold inject / AUTO-APPLY does not ship.

## Design
Single coder, same tools as fast_v4. Self-contained alias (4-file) + may_v1 checklists. Sampling: think 512 / max_output 8192.
