# final_reproducible_v1

Canonical single-agent package for a reproducible Kaggle `submission.zip`.

- Base: team `phase2_budgetfit_v9` (documented LB **0.17**, ref 58405808) — preserved as history; this folder is the upgraded, independently runnable package.
- Model: `gemma-4-31b-it-qat-w4a16-ct` only.
- Budget: 300s timeout · 28 tool calls · 8 minutes · 50 turns.
- Adapters: none (LoRA weights incomplete in repo; not referenced).
- Build: `python scripts/build_submission_zip.py`
- Validate: `python scripts/validate_submission_package.py --zip submission.zip`

Kaggle leaderboard score for this exact package: **not run** until uploaded.
