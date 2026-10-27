# DATA 266 Group 4 — Final Project Report

**Course:** DATA 266 · Generative AI · Fall 2026 · SJSU  
**Team:** Group 4  
**Competition:** [Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  

**Pointers:** overview + architecture → [`README.md`](../README.md) · live checklist → [`GROUP_STATUS.md`](../GROUP_STATUS.md) · plan → [`PROJECT_PLAN.md`](../PROJECT_PLAN.md)

---

## Progress snapshot (fill scores after Kaggle)

| Phase | Local work | Status | What's pending |
|---|---|---|---|
| **1** Setup + baseline | Notes, data, split, baseline agent + zip | 🟢 Local done | **Kaggle baseline submit + score** |
| **2** Experiments | Prompting, retrieval, multi-agent, budgets, LoRA scaffold, failed approach | 🟢 Local done | **Weekly Kaggle submits + scores** |
| **3** Merge + analysis | Candidate zip staged | ⚪ Later | Pick best scorer after LB numbers |
| **4** Final report body | This outline | ⚪ Later | Methods/results after scores; contribution table |
| **5** Presentation | — | ⚪ Later | Slides + peer review |

### Phase 1 subtasks

| Subtask | Status | What's pending |
|---|---|---|
| Competition understanding (G.1 notes) | Done | — |
| Data / env + local split | Done | — |
| Baseline agent (`agent/baseline/`) + `submissions/submission.zip` | Done | — |
| **Kaggle baseline submission** | Pending | Upload by Nov 1; record score below |

### Phase 2 subtasks

| Subtask | Status | What's pending |
|---|---|---|
| Prompting (`submission_prompting_v1.zip`) | Done | Kaggle score |
| Retrieval (`submission_retrieval_v1.zip`) | Done | Kaggle score |
| Multi-agent (`submission_multagent_v1.zip`) | Done | Kaggle score |
| Budgets + failed approach doc | Done | — |
| LoRA scaffold | Done | Optional train later |
| **Kaggle weekly submissions** | Pending | 1 zip/day; screenshots in `submissions/evidence/` |

---

## 1. Introduction

- Selected competition and why it fits GenAI / agents  
- Problem statement (issue + repo → patch → tests)  
- Team objective  

*Draft later in Phase 4 — reuse README + proposal.*

---

## 2. Competition understanding (G.1)

- Task, inputs/outputs, metric, submission format, constraints  

*Done locally — see `docs/competition_notes.md`. Re-check live Kaggle pages before first submit.*

---

## 3. Data and environment (G.2)

- Public 129 tasks; local split (`data/splits/local_split.json`) — **97 train / 32 val, seed 42**  
- Selective download ~880MB (skipped `snapshots/` ~21GB)  

*Local work done. Optional: note any smoke-test later.*

---

## 4. Baseline agent (G.2)

- Minimal design; path `agent/baseline/`  
- Packaged zip: `submissions/submission.zip`  
- **Baseline Kaggle score:** pending submit  

| Run | Date | Score | Notes |
|---|---|---|---|
| baseline_v1 | | *pending Kaggle* | Local zip ready |

---

## 5. Methods and experiments (G.3)

Local experiment packages are ready. **Kaggle scores still open.**

### 5.1 Prompting
See `experiments/prompting/` · zip `submissions/submission_prompting_v1.zip`

### 5.2 Retrieval
See `experiments/retrieval/` · zip `submissions/submission_retrieval_v1.zip`

### 5.3 Tools / multi-agent
See `experiments/tools/` · zip `submissions/submission_multagent_v1.zip`

### 5.4 LoRA (if used)
Scaffold only — `experiments/lora/` (no weights yet)

### 5.5 Failed approach (required)
See `logs/experiments/failed_approach.md` (8-minute budget)

---

## 6. Results (G.4 / G.6)

- Score over time; best vs baseline; class standing  

| Date | Change | Kaggle | Notes |
|---|---|---|---|
| | baseline | *pending* | |
| | prompting_v1 | *pending* | |
| | retrieval_v1 | *pending* | |
| | multagent_v1 | *pending* | |

Source: `logs/experiments/experiment_log.csv` · screenshots: `submissions/evidence/`

---

## 7. Challenges and resources

*TODO after Kaggle runs (timeouts, tool limits, compute).*

---

## 8. Lessons learned and future work

*TODO in Phase 4.*

---

## 9. Contribution table

| Member | Responsibilities | Work completed |
|---|---|---|
| Ameya Satish Khond | | |
| Centhurvelan Ramalingam Sakthivel | | |
| Naga Sai Haritha Gottumukkala | | |
| Prathmesh Mankar | | |
| Rajesh Paruchuri | | |
| Ritika Mukesh Neema | | |
| Sneha Singh | | |
| Tejas Nandkishor Sawant | | |

---

## 10. References

- Kaggle competition pages  
- Proposal PDF; `docs/phase2_research_brief.md`  
- LoRA; SWE-bench; SWE-agent; ReAct  

*TODO: full citations*
