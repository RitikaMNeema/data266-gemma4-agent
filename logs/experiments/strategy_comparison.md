# Phase 2 — Strategy comparison (local)

Scores fill in after Kaggle submits. Each strategy is a **folder** under `kaggle_submissions/` — zip locally before upload.

| Strategy | Folder | What changed vs baseline | Expected benefit | Kaggle score | vs baseline |
|---|---|---|---|---|---|
| Baseline (P1) | `kaggle_submissions/phase1_baseline/` | Minimal prompt + 6 tools | Reference | _TBD_ | — |
| Prompting v1 | `kaggle_submissions/phase2_prompting_v1/` | Plan–act–verify prompt; 5m/28 calls | Better localization + fewer loops | _TBD_ | _TBD_ |
| Retrieval v1 | `kaggle_submissions/phase2_retrieval_v1/` | + graph tools + retrieval instructions | Better file/symbol find | _TBD_ | _TBD_ |
| Multi-agent v1 | `kaggle_submissions/phase2_multagent_v1/` | Read-only analyzer + coder | Cleaner diagnose vs edit | _TBD_ | _TBD_ |
| Budget 8m (failed) | use `experiments/prompting/budgets/eval_8m_32.yaml` | Too long per task | Often timeouts — **do not prefer** | _TBD optional_ | see failed_approach.md |

**G.3 requirement:** ≥2 strategies compared → use Prompting vs Retrieval (or Multi-agent) once scores exist.  
How to zip/upload: `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`
