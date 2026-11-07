# Phase 2 — Strategy comparison (G.3)

Side-by-side vs baseline. Chronological scores → `performance_over_time.md`. Run log → `experiment_log.csv`.

| Strategy | Folder | What changed | Kaggle / status | vs baseline |
|---|---|---|---|---|
| Baseline | `phase1_baseline/` | Minimal prompt + 6 tools | **0.12** | — |
| Prompting v1 | `phase2_prompting_v1/` | Plan–act–verify; 5m/28 | 0.06 | −0.06 |
| Fast v1 | `phase2_fast_v1/` | Short loop; think 512 | **0.12** | 0 |
| Fast v2 | `phase2_fast_v2/` | 15-call cap | 0.08 | −0.04 |
| Fast v3 | `phase2_fast_v3/` | Session 5→6 min | **0.13** | +0.01 |
| Fast v4 | `phase2_fast_v4/` | No `write_file`; alias prompt | **0.13** | +0.01 |
| Fast v5 | `phase2_fast_v5/` | HARD STOP ≥4 files + `field_alias` | dry-run 4/5 | — |
| Retrieval v2 | `phase2_retrieval_v2/` | Graph tools + cookbooks + HARD STOP | **0.12** (ref 58038995) | 0 (tied baseline; −0.01 vs fast) |
| Multi-agent | `phase2_multagent_v1/` | Analyzer + coder (owner Rajesh; Kaggle upload Sneha) | dry-run pending | — |
| Budget 8m | `experiments/budgets/eval_8m_32.yaml` | Too long per task | not submitted | see `failed_approach.md` |

**G.3:** ≥2 strategies compared — prompting (0.06) vs fast_v3 (0.13) already covers this.
