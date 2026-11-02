# Phase 2 — Strategy comparison (local)

Scores fill in after Kaggle submits. Each strategy is a **folder** under `kaggle_submissions/` — zip locally before upload.

| Strategy | Folder | What changed vs baseline | Expected benefit | Kaggle score | vs baseline |
|---|---|---|---|---|---|
| Baseline (P1) | `kaggle_submissions/phase1_baseline/` | Minimal prompt + 6 tools | Reference | 0.12 | — |
| Prompting v1 | `kaggle_submissions/phase2_prompting_v1/` | Plan–act–verify prompt; 5m/28 calls; 60 turns | Better localization + fewer loops | 0.06 | −0.06 |
| Fast v1 | `kaggle_submissions/phase2_fast_v1/` | Baseline budget; one real test; thinking 512 | Finish inside 5 min | **0.12** | 0 (tied) |
| Fast v2 | `kaggle_submissions/phase2_fast_v2/` | 15-call cap | Cut loops | **0.08** | −0.04 |
| Fast v3 | `kaggle_submissions/phase2_fast_v3/` | Same as fast_v1; session 5 → 6 min | Tasks that die at 5 min can finish | submitted (ref 57859685) | _TBD_ |
| Fast v4 | `kaggle_submissions/phase2_fast_v4/` | No write_file; alias/may_v1 prompt; dry-run env fixed | Cleaner patches; 3/5 local PASS; chase notebooks cleared 14371/14186 | today LB | _TBD_ |
| Retrieval v1 | `kaggle_submissions/phase2_retrieval_v1/` | Fast loop + one `search_similar_code` | Better file/symbol find | hold | only if score > 0.12 |
| Multi-agent v1 | `kaggle_submissions/phase2_multagent_v1/` | Analyzer once (no shell) + coder | Cleaner diagnose vs edit | hold | hold |
| Budget 8m (failed) | `experiments/budgets/eval_8m_32.yaml` | Too long per task | Often timeouts — **do not prefer** | _TBD optional_ | see failed_approach.md |

**G.3 requirement:** ≥2 strategies compared → use Prompting vs Retrieval (or Multi-agent) once scores exist.  
How to zip/upload: `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`
