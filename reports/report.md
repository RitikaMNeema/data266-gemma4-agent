# DATA 266 Group 4 — Final Project Report

**Course:** DATA 266 · Generative AI · Fall 2026 · SJSU  
**Team:** Group 4  
**Competition:** [Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  

**Pointers:** overview + architecture → [`README.md`](../README.md) · live checklist → [`GROUP_STATUS.md`](../GROUP_STATUS.md) · plan → [`PROJECT_PLAN.md`](../PROJECT_PLAN.md) · submit folders → [`../kaggle_submissions/README.md`](../kaggle_submissions/README.md)

---

## Progress snapshot (fill scores after Kaggle)

| Phase | Local work | Status | What's pending |
|---|---|---|---|
| **1** Setup + baseline | Notes, data, split, `kaggle_submissions/phase1_baseline/` | 🟢 Local done | **Zip folder → Kaggle baseline submit + score** |
| **2** Experiments | Prompting / retrieval / multi-agent folders + budgets / LoRA scaffold / failed approach | 🟢 Local done | **Weekly Kaggle submits + scores** |
| **3** Merge + analysis | Not started | ⚪ Later | Pick best scorer after LB numbers |
| **4** Final report body | This outline | ⚪ Later | Methods/results after scores; contribution table |
| **5** Presentation | — | ⚪ Later | Slides + peer review |

### Phase 1 subtasks

| Subtask | Status | What's pending |
|---|---|---|
| Competition understanding (G.1 notes) | Done | — |
| Data / env + local split | Done | — |
| Baseline agent (`agent/baseline/` → `kaggle_submissions/phase1_baseline/`) | Done | — |
| **Kaggle baseline submission** | Pending | Zip `phase1_baseline/` by Nov 1; record score below |

### Phase 2 subtasks

| Subtask | Status | What's pending |
|---|---|---|
| Prompting (`kaggle_submissions/phase2_prompting_v1/`) | Done | Zip + Kaggle score |
| Retrieval (`kaggle_submissions/phase2_retrieval_v1/`) | Done | Zip + Kaggle score |
| Multi-agent (`kaggle_submissions/phase2_multagent_v1/`) | Done | Zip + Kaggle score |
| Budgets + failed approach doc | Done | — |
| LoRA scaffold | Done (optional by design) | Train only after scores + plateau — see notebook Phase 2.5 |
| **Kaggle weekly submissions** | Pending | 1 folder/day zipped; screenshots in `kaggle_submissions/evidence/` |

---

## 1. Introduction

- Selected competition and why it fits GenAI / agents  
- Problem statement (issue + repo → patch → tests)  
- Team objective  

*Draft later in Phase 4 — reuse README + proposal.*

---

## 2. Competition understanding (G.1)

- Task, inputs/outputs, metric, submission format, constraints  

*Done locally — see `reference_docs/competition_notes.md`. Re-check live Kaggle pages before first submit.*

---

## 3. Data and environment (G.2)

- Public 129 tasks; local split (`data/splits/local_split.json`) — **97 train / 32 val, seed 42**  
- Selective download ~880MB (skipped `snapshots/` ~21GB)  

*Local work done. Optional: note any smoke-test later.*

---

## 4. Baseline agent (G.2)

- Dev source: `agent/baseline/`  
- Submit folder: `kaggle_submissions/phase1_baseline/` (zip locally for Kaggle)  
- **Baseline Kaggle score:** pending submit  

| Run | Date | Score | Notes |
|---|---|---|---|
| baseline_v1 | | *pending Kaggle* | Folder ready; zip at submit time |

---

## 5. Methods and experiments (G.3)

Local experiment packages are ready as **folders**. **Kaggle scores still open.**

### 5.1 Prompting
Edit/submit: `kaggle_submissions/phase2_prompting_v1/`

### 5.2 Retrieval
Edit/submit: `kaggle_submissions/phase2_retrieval_v1/`

### 5.3 Tools / multi-agent
Edit/submit: `kaggle_submissions/phase2_multagent_v1/`

### 5.4 LoRA (optional — deferred)
Scaffold only — `experiments/lora/` (no weights).  
**Why optional:** LoRA is last in our architecture; we need Kaggle scores and a stable prompt/tools loop first. Documented in notebook Phase 2.5.

### 5.5 Failed approach (required)
See `logs/experiments/failed_approach.md` (8-minute budget)

---

## 6. Results (G.4 / G.6)

- Score over time; best vs baseline; class standing  

| Date | Change | Kaggle | Notes |
|---|---|---|---|
| | phase1_baseline | *pending* | |
| | phase2_prompting_v1 | *pending* | |
| | phase2_retrieval_v1 | *pending* | |
| | phase2_multagent_v1 | *pending* | |

Source: `logs/experiments/experiment_log.csv` · screenshots: `kaggle_submissions/evidence/`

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
- Proposal PDF; `reference_docs/phase2_research_brief.md`  
- LoRA; SWE-bench; SWE-agent; ReAct  

*TODO: full citations*
