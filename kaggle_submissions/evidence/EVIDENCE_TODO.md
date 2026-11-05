# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## All agents + score

| Agent | Score |
|---|---|
| `phase1_baseline` | **0.12** |
| `phase2_prompting_v1` | 0.06 |
| `phase2_fast_v1` | **0.12** |
| `phase2_fast_v2` | 0.08 |
| `phase2_fast_v3` | **0.13** |
| `phase2_fast_v4` | **0.13** |
| `phase2_fast_v5` | dry-run 4/5 (not submitted) |
| `phase2_retrieval_v2` | Nov 5 ref 58015858 — error (no score); retry pending |
| `phase2_multagent_v1` | not submitted |

### Submissions screenshot

All scored LB submits (proof for table above):

<img src="kaggle_submissions_all_nov4.webp" alt="Kaggle submissions" width="720" />

---

## All agents (build → run → score)

| Agent | Built by | Ran / submitted by | Submit date | Score | Kaggle notebook URL | Version |
|---|---|---|---|---|---|---|
| `phase1_baseline` | Sneha | Ritika | Oct 27 | **0.12** | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 4 |
| `phase2_prompting_v1` | Sneha | Ritika | Oct 28 | 0.06 | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 5 |
| `phase2_fast_v1` | Sneha | Sneha | Oct 29–30 | **0.12** | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 8 |
| `phase2_fast_v2` | Sneha | Sneha | Oct 30 | 0.08 | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 15 |
| `phase2_fast_v3` | Sneha | Sneha | Oct 31 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 20 |
| `phase2_fast_v4` | Sneha | Sneha | Nov 2 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 25 |
| `phase2_fast_v5` | Sneha + Ritika | Ritika (running) | — | dry-run 4/5 | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 48 |
| `phase2_retrieval_v2` | Sneha | Sneha | Nov 5 | — (error, ref 58015858) | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 42 |
| `phase2_multagent_v1` | Sneha | — | — | not submitted | https://www.kaggle.com/code/snehasjsu/gemma-notebook | 51 |
| *(new agent)* | | | | | *(member notebook URL)* | |

**Version:** notebook Save `N` used **before we packaged that agent's zip**. Same notebook URL for fast dry-runs. Full link = notebook URL + `/versions/N`. Leave blank if no zip yet (e.g. fast_v5).

**Add a teammate row:** put their notebook URL in the URL column; fill Version after each Save.

Day-by-day history → `logs/experiments/experiment_log.csv` · `logs/experiments/performance_over_time.md`
