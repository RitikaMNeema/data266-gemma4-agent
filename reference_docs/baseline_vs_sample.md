# Baseline vs official sample_submission (Phase 1)

Compared `agent/baseline/` (synced to `kaggle_submissions/phase1_baseline/`) to `data/raw/sample_submission/`.

| Item | Sample | Our baseline |
|---|---|---|
| Model | gemma-4-31b-it-qat-w4a16-ct | same |
| Tools syntax | bare names (`- run_command`) | aligned to sample |
| Graph tools | yes | no (Phase 1 minimal) |
| Sub-agent | code_analyzer | no |
| LoRA adapters | dummy main_lora / tool_lora | no |
| eval budgets | 60s / 10 calls / 1 min | 90s / 30 calls / 5 min |

Phase 1 goal is a **valid minimal** agent we can improve on, not copy the full sample.  
**Submit:** baseline scored **0.12**. Latest scored fast agent also **0.12**. Next zip is `kaggle_submissions/phase2_fast_v2/` — see `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`.
