# final_reproducible_v3

Phase 3 recovery package after **v2 scored 0.15** (below v1 0.17).

## Architecture (requirements-compliant)
| Choice | Value | Why |
|---|---|---|
| Model | `gemma-4-31b-it-qat-w4a16-ct` | Only permitted Gemma 4 family; 31B QAT is the team/competition default. Smaller E2B/E4B or MoE variants are **not** used — no evidence they beat 31B here. |
| Shape | **Single root repair agent** | Multi-agent 0.08, ensemble 0.10, pipeline ≤0.13, LoRA 0.10 all underperformed. |
| Prompt | Byte-equivalent to Ritika `phase2_budgetfit_v10` | LB **0.17** (ref 58449389), tied team best; cleaner than v9, better than v11 (0.15). |
| Budget | 8 min / 28 calls / 80 turns / 240s | Same proven Budget-Fit band. |
| Sampling | temp 0.2, think 4096 | Same as v10. |
| Adapters | None | Incomplete / prior LoRA no-lift. |

## What we are NOT doing (measured failures)
- v2-style long FastAPI cookbooks + remove `write_file` → **0.15**
- v11-style extra top-3 reading / sample-run-first → **0.15**, more empty patches
- Parallel/sequential multi-agent redesigns → ≤0.13

## Score status
This package mirrors the **0.17** v10 architecture. New LB score for this exact folder name: **not run** until submitted.
