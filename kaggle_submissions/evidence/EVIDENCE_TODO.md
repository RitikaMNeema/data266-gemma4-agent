# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## All agents + score

| Agent | Architecture | Score |
|---|---|---|
| `phase1_baseline` | Baseline | **0.12** |
| `phase2_prompting_v1` | Structured CoT | 0.06 |
| `phase2_fast_v1` | Fast loop | **0.12** |
| `phase2_fast_v2` | Fast loop | 0.08 |
| `phase2_fast_v3` | Fast loop | **0.13** |
| `phase2_fast_v4` | Fast loop | **0.13** |
| `phase2_retrieval_v2` | Graph retrieval | **0.12** (ref 58038995) |
| `phase2_multagent_v1` | Multi-agent | **0.08** |
| `phase2_lora_v1` | LoRA | **0.10** (ref 58147267; timeout 58114338) |
| `phase2_budgetfit_v1` | Budget-Fit | not submitted |

### Submissions screenshot

All scored LB submits (proof for table above):

<img src="kaggle_submissions_all_nov4.webp" alt="Kaggle submissions" width="720" />

---

## All agents (build → run → score)

| Agent | Architecture | Built by | Ran / submitted by | Submit date | Score | Kaggle notebook URL | Version |
|---|---|---|---|---|---|---|---|
| `phase1_baseline` | Baseline | Sneha | Ritika | Oct 27 | **0.12** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/4 | 4 |
| `phase2_prompting_v1` | Structured CoT | Sneha | Ritika | Oct 28 | 0.06 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/6 | 6 |
| `phase2_fast_v1` | Fast loop | Sneha | Sneha | Oct 29–30 | **0.12** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/11 | 11 |
| `phase2_fast_v2` | Fast loop | Sneha | Sneha | Oct 30 | 0.08 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/18 | 18 |
| `phase2_fast_v3` | Fast loop | Sneha | Sneha | Oct 31 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/25 | 25 |
| `phase2_fast_v4` | Fast loop | Sneha | Sneha | Nov 2 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/35 | 35 |
| `phase2_retrieval_v2` | Graph retrieval | Sneha | Sneha | Nov 5–6 | **0.12** (ref 58038995) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45 | 45 |
| `phase2_multagent_v1` | Multi-agent | Rajesh | Sneha | Nov 6 | **0.08** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/62 | 62 |
| `phase2_lora_v1` | LoRA | Sneha | Sneha | Nov 8–9 | **0.10** (ref 58147267) | https://www.kaggle.com/code/snehasjsu/group4-lora-ab/versions/23 | 23 |
| `phase2_budgetfit_v1` | Budget-Fit | Sneha | Sneha | Nov 12 | not submitted | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45 | 45 |

Previous notebook saves used before those zips:

| Architecture | Save | Notebook |
|---|---|---|
| Baseline | 4 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/4 |
| Structured CoT | 6 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/6 |
| Fast loop | 11 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/11 |
| Fast loop | 18 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/18 |
| Fast loop | 25 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/25 |
| Fast loop | 35 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/35 |
| Graph retrieval | 39–45 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/41 |
| Multi-agent | 62 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/62 |
| LoRA | 23 | https://www.kaggle.com/code/snehasjsu/group4-lora-ab/versions/23 |

**Version:** notebook Save `N` used **before we packaged that agent's zip**. Same notebook URL for fast dry-runs. Full link = notebook URL + `/versions/N`. Leave blank if no zip yet (e.g. a folder not yet zipped).

**Add a teammate row:** put their notebook URL in the URL column; fill Version after each Save.

Day-by-day history → `logs/experiments/experiment_log.csv` · `logs/experiments/performance_over_time.md`
