# experiments/

**Agent configs for Phase 2 live in `kaggle_submissions/phase2_*/`** (edit there, then zip). `phase2_fast_v2/` (15-call cap) scored **0.08**. Do not resubmit it.  
This folder only holds **extras** that are not a full submit package:

| Path | What |
|---|---|
| `budgets/` | Optional `eval_config` variants (copy into a phase2 folder to try). Best: `eval_8m_28.yaml` (Budget-Fit, **0.17**) |
| `lora/` | LoRA research notes; LB agent is `kaggle_submissions/phase2_lora_v1/` (**0.10**, no lift) |

Do not put duplicate `agent.yaml` trees here.
