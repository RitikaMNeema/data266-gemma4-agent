# G.4 — Performance over time

| Date | Folder submitted | Architecture | Kaggle score | Notebook | Notes |
|---|---|---|---|---|---|
| Oct 27 | `phase1_baseline/` | Baseline | 0.12 | [v4](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/4) | Phase 1 baseline (ref 57713680). First LB score. |
| Oct 28 | `phase2_prompting_v1/` | Structured CoT | 0.06 | [v6](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/6) | Plan–act–verify (ref 57749125). Below baseline. Do not resubmit. |
| Oct 29–30 | `phase2_fast_v1/` | Fast loop | 0.12 | [v11](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/11) | Tied baseline (ref 57789284). No gain. |
| Oct 30 | `phase2_fast_v2/` | Fast loop | 0.08 | [v18](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/18) | 15-call cap (ref 57823607). Worse. Do not resubmit. |
| Oct 31 | `phase2_fast_v3/` | Fast loop | **0.13** | [v25](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/25) | Scored Nov 2 (ref 57859685). Session 5 → 6 min. New LB best. Do not re-upload. |
| Nov 2 | `phase2_fast_v4/` | Fast loop | **0.13** | [v35](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/35) | Scored Nov 3; tied v3. Same 6m/30; no-write_file + prompt did not lift LB. Do not re-upload. |
| Nov 3 | `phase2_retrieval_v2/` dry-run | Graph retrieval | (local 4/5) | [v45](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45) | Graph + cookbooks; think 256; 14371 params-only. |
| Nov 5 | `phase2_retrieval_v2/` | Graph retrieval | — (error) | [v45](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45) | Ref 58015858 Notebook Threw Exception; no score. |
| Nov 6 | `phase2_retrieval_v2/` | Graph retrieval | **0.12** | [v45](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45) | Minimal zip retry (ref 58038995). No lift vs fast 0.13. Do not resubmit. |
| Nov 6 | `phase2_multagent_v1/` | Multi-agent | **0.08** | [v62](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/62) | Scored ~Nov 7. Below fast **0.13**. Do not resubmit. Dry-run ≠ LB. |
| Nov 7 | `phase2_lora_v1/` dry-runs | LoRA | (local 3/5→4/5) | — | Train smoke + AB dry-runs; GATE_PASS only with notebook gold inject ≠ LB zip. |
| Nov 8 | `phase2_lora_v1/` | LoRA | — (timeout) | — | Ref **58114338** Notebook Timeout (7m/40). |
| Nov 8–9 | `phase2_lora_v1/` | LoRA | **0.10** | [v23](https://www.kaggle.com/code/snehasjsu/group4-lora-ab/versions/23) | Ref **58147267** (5m/30). Below fast **0.13**. Do not resubmit. |
| Nov 12 | `phase2_budgetfit_v1/` | Budget-Fit | not submitted | [gemma-notebook](https://www.kaggle.com/code/snehasjsu/gemma-notebook) | Zip ready. Same 31B model. Direct upload. |

Zip each folder locally before upload — see `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`. Large LoRA zip → `HOW_TO_SUBMIT_LORA.md`.
