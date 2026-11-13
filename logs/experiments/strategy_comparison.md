# Phase 2 — Strategy comparison (G.3)

Side-by-side vs baseline. Chronological scores → `performance_over_time.md`. Run log → `experiment_log.csv`.

| Strategy | Architecture | Folder | What changed | Kaggle / status | vs baseline | Notebook |
|---|---|---|---|---|---|---|
| Baseline | Baseline | `phase1_baseline/` | Minimal prompt + 6 tools | **0.12** | — | [v4](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/4) |
| Prompting v1 | Structured CoT | `phase2_prompting_v1/` | Plan–act–verify; 5m/28 | 0.06 | −0.06 | [v6](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/6) |
| Fast v1 | Fast loop | `phase2_fast_v1/` | Short loop; think 512 | **0.12** | 0 | [v11](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/11) |
| Fast v2 | Fast loop | `phase2_fast_v2/` | 15-call cap | 0.08 | −0.04 | [v18](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/18) |
| Fast v3 | Fast loop | `phase2_fast_v3/` | Session 5→6 min | **0.13** | +0.01 | [v25](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/25) |
| Fast v4 | Fast loop | `phase2_fast_v4/` | No `write_file`; alias prompt | **0.13** | +0.01 | [v35](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/35) |
| Retrieval v2 | Graph retrieval | `phase2_retrieval_v2/` | Graph tools + cookbooks + HARD STOP | **0.12** (ref 58038995) | 0 (tied baseline; −0.01 vs fast) | [v45](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45) |
| Multi-agent | Multi-agent | `phase2_multagent_v1/` | LB-safe single coder (fast_v4 checklists) | **0.08** | −0.05 vs fast | [v62](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/62) |
| LoRA | LoRA | `phase2_lora_v1/` | Traj short PEFT `main_lora` r16; 5m/30 after 7m timeout | **0.10** (ref 58147267) | −0.03 vs fast | [v23](https://www.kaggle.com/code/snehasjsu/group4-lora-ab/versions/23) |
| Budget-Fit | Budget-Fit | `phase2_budgetfit_v1/` | Public pacing: think 4096, 8 min / 28 calls, edit by call 12 | not submitted | — | [gemma-notebook](https://www.kaggle.com/code/snehasjsu/gemma-notebook) |
| Budget 8m | Budgets | `experiments/budgets/eval_8m_32.yaml` | Too long per task | not submitted | see `failed_approach.md` | — |

**G.3:** ≥2 strategies compared — prompting (0.06) vs fast_v3 (0.13) already covers this. LoRA **0.10** is a measured no-lift (see `failed_approach.md`).
