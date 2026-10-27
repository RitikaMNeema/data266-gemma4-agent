# Phase 2 — Strategy comparison (local)

Scores fill in after Kaggle submits. Strategies are ready as zips.

| Strategy | Zip | What changed vs baseline | Expected benefit | Kaggle score | vs baseline |
|---|---|---|---|---|---|
| Baseline (P1) | `submission.zip` | Minimal prompt + 6 tools | Reference | _TBD_ | — |
| Prompting v1 | `submission_prompting_v1.zip` | Plan–act–verify prompt; 5m/28 calls | Better localization + fewer loops | _TBD_ | _TBD_ |
| Retrieval v1 | `submission_retrieval_v1.zip` | + graph tools + retrieval instructions | Better file/symbol find | _TBD_ | _TBD_ |
| Multi-agent v1 | `submission_multagent_v1.zip` | Read-only analyzer + coder | Cleaner diagnose vs edit | _TBD_ | _TBD_ |
| Budget 8m (failed) | use `budgets/eval_8m_32.yaml` | Too long per task | Often timeouts — **do not prefer** | _TBD optional_ | see failed_approach.md |

**G.3 requirement:** ≥2 strategies compared → use Prompting vs Retrieval (or Multi-agent) once scores exist.
