# Phase 2 — Strategy comparison (local)

Scores fill in after Kaggle submits. Each strategy is a **folder** under `kaggle_submissions/` — zip locally before upload.

| Strategy | Folder | What changed vs baseline | Expected benefit | Kaggle score | vs baseline |
|---|---|---|---|---|---|
| Baseline (P1) | `kaggle_submissions/phase1_baseline/` | Minimal prompt + 6 tools | Reference | 0.12 | — |
| Prompting v1 | `kaggle_submissions/phase2_prompting_v1/` | Plan–act–verify prompt; 5m/28 calls; 60 turns | Better localization + fewer loops | 0.06 | −0.06 |
| Fast v1 (next) | `kaggle_submissions/phase2_fast_v1/` | Baseline budget; one real test from the issue; one retry edit; thinking 512 | Finish inside 5 min and submit a real edit | _upload_ | _TBD_ |
| Retrieval v1 | `kaggle_submissions/phase2_retrieval_v1/` | Fast loop + one `search_similar_code`. Prompt rewritten Oct 29. | Better file/symbol find | hold | upload only after fast_v1 > 0.12 |
| Multi-agent v1 | `kaggle_submissions/phase2_multagent_v1/` | Analyzer once (no shell) + coder on the fast loop. Rewritten Oct 29. | Cleaner diagnose vs edit | hold | upload only after fast_v1 > 0.12 |
| Budget 8m (failed) | `experiments/budgets/eval_8m_32.yaml` | Too long per task | Often timeouts — **do not prefer** | _TBD optional_ | see failed_approach.md |

**G.3 requirement:** ≥2 strategies compared → use Prompting vs Retrieval (or Multi-agent) once scores exist.  
How to zip/upload: `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`
