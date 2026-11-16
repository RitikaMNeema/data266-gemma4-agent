# Budget / sampling ablations

Copy a chosen yaml into a `kaggle_submissions/phase2_*/` folder as `eval_config.yaml`, then zip that folder for Kaggle. Change **one** knob per run.

## Measured on LB

| Setting | Where | Result |
|---|---|---|
| 5 min / **15** calls | `phase2_fast_v2/` | **0.08** — too few calls; do not resubmit |
| **6** min / 30 calls | `phase2_fast_v3/` / `v4` | **0.13** — team best |
| **7** min / 40 calls | `phase2_lora_v1` first zip | **Notebook Timeout** (ref 58114338) |
| **5.0** min / 30 calls | `phase2_lora_v1` retry | **0.10** (ref 58147267); no timeout, still below fast |

**Rule of thumb:** ~12h / ~120 tasks ⇒ ≤**5–6** min/task. LoRA is slower than base — prefer **≤5.0** / ≤30. Do **not** ship 7–8 min.

## Local variant files

| Variant | max_time_minutes | max_tool_calls | Why |
|---|---|---|---|
| (fast_v3/v4 in phase folders) | 6 | 30 | Current LB best budget |
| `eval_5m_24.yaml` | 5 | 24 | Slightly tighter tools |
| `eval_4m_28.yaml` | 4 | 28 | More tasks fit in 12h |
| `eval_8m_32.yaml` | 8 | 32 | **Ineffective** — see `logs/experiments/failed_approach.md` |

LoRA live config lives in `kaggle_submissions/phase2_lora_v1/eval_config.yaml` (**5.0 / 30**). Details → `failed_approach.md` + `HOW_TO_SUBMIT_LORA.md`.
