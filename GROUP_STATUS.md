# Group 4 — Status

**Repo:** https://github.com/RitikaMNeema/data266-gemma4-agent  
**Competition:** [Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Deadlines:** course baseline Nov 1 · Kaggle final Dec 2, 2026 · **Last updated:** 2026-11-12 (PST)  

Live status only. Plan → [`PROJECT_PLAN.md`](PROJECT_PLAN.md) · Architectures (2–3 each) → [`logs/experiments/member_architectures.md`](logs/experiments/member_architectures.md) · Experiments → [`logs/experiments/experiment_log.csv`](logs/experiments/experiment_log.csv) · Evidence → [`kaggle_submissions/evidence/EVIDENCE_TODO.md`](kaggle_submissions/evidence/EVIDENCE_TODO.md)

**Data:** selective ~880 MB → `data/raw/` (skip `snapshots/` ~21 GB). See [README §2.4](README.md#24-competition-data--required-team).

---

## Scoreboard (G.1–G.6)

| ID | Component | Marks | Status | What's pending |
|---|---|---|---|---|
| G.1 | Competition understanding + setup | 5 | 🟡 | Re-check live Kaggle Overview/Rules |
| G.2 | Data/env + baseline | 5 | 🟢 0.12 | Evidence screenshot ✅ |
| G.3 | Experiments | 5 | 🟡 LB **0.13** | LoRA **0.10** (no lift); multagent **0.08**; need new lever above 0.13 |
| G.4 | Kaggle tracking | 5 | 🟡 | Evidence for retrieval 0.12 if still missing |
| G.5 | Report + presentation | 5 | ⚪ | `reports/report.md` + slides |
| G.6 | Ranking vs baseline | 10 | ⚪ | Final best vs 0.12 |
| | **Total** | **35** | | |

---

## Kaggle submits

After each score: update this table + `experiment_log.csv` + `EVIDENCE_TODO.md`. **1 submit / day.**

| Folder | Architecture | Score | Built by | Submitted by | Date | Notebook | Notes |
|---|---|---|---|---|---|---|---|
| `phase1_baseline/` | Baseline | **0.12** | Sneha | Ritika | Oct 27 | [gemma-notebook v4](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/4) | do not resubmit |
| `phase2_prompting_v1/` | Structured CoT | 0.06 | Sneha | Ritika | Oct 28 | [gemma-notebook v6](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/6) | do not resubmit |
| `phase2_fast_v1/` | Fast loop | **0.12** | Sneha | Sneha | Oct 29–30 | [gemma-notebook v11](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/11) | do not resubmit |
| `phase2_fast_v2/` | Fast loop | 0.08 | Sneha | Sneha | Oct 30 | [gemma-notebook v18](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/18) | do not resubmit |
| `phase2_fast_v3/` | Fast loop | **0.13** | Sneha | Sneha | Oct 31 | [gemma-notebook v25](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/25) | ref 57859685 |
| `phase2_fast_v4/` | Fast loop | **0.13** | Sneha | Sneha | Nov 2 | [gemma-notebook v35](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/35) | tied v3 |
| `phase2_retrieval_v2/` | Graph retrieval | **0.12** | Sneha | Sneha | Nov 5–6 | [gemma-notebook v45](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45) | ref **58038995**; do not resubmit |
| `phase2_multagent_v1/` | Multi-agent | **0.08** | Rajesh | Sneha | Nov 6 | [gemma-notebook v62](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/62) | below fast 0.13; do not resubmit |
| `phase2_lora_v1/` | LoRA | **0.10** | Sneha | Sneha | Nov 8–9 | [group4-lora-ab v23](https://www.kaggle.com/code/snehasjsu/group4-lora-ab/versions/23) | ref **58147267** (5m/30); below fast 0.13; prior 7m zip timeout **58114338**; do not resubmit |
| `phase2_ritika_names_first_v1/` | Names-first | pending | Ritika | Ritika | Nov 4 | | ref 57992173; dry-run 4/5; Ritika arch 1 |
| `phase2_budgetfit_v1/` | Budget-Fit | not submitted | Sneha | Sneha | Nov 12 | [gemma-notebook](https://www.kaggle.com/code/snehasjsu/gemma-notebook) | zip ready in Downloads; same 31B model; direct upload |

---

## Phase status

| Phase | Window | Status | Pending |
|---|---|---|---|
| 0 Proposal | done | 🟢 | — |
| 1 Baseline | Oct 26 – Nov 1 | 🟢 0.12 | — |
| 2 Experiments | Nov 2 – Nov 15 | 🟡 best **0.13** | beat 0.13 |
| 3 Merge | Nov 16 – Nov 25 | ⚪ | pick best; error analysis |
| 4 Final | Nov 26 – Dec 2 | ⚪ | final submit + report |
| 5 Present | Early Dec | ⚪ | slides + peer review |

---

## Current focus

1. Do **not** resubmit multagent / retrieval / prompting / fast_v2 / LoRA  
2. Keep LB best **0.13** (fast_v3/v4) as reference  
3. Next submit only if a new lever can beat **0.13**
