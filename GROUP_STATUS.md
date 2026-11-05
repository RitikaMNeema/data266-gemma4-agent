# Group 4 — Status

**Repo:** https://github.com/RitikaMNeema/data266-gemma4-agent  
**Competition:** [Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Deadlines:** course baseline Nov 1 · Kaggle final Dec 2, 2026 · **Last updated:** 2026-11-05  

Live status only. Plan → [`PROJECT_PLAN.md`](PROJECT_PLAN.md) · Architectures (2–3 each) → [`logs/experiments/member_architectures.md`](logs/experiments/member_architectures.md) · Experiments → [`logs/experiments/experiment_log.csv`](logs/experiments/experiment_log.csv) · Evidence → [`kaggle_submissions/evidence/EVIDENCE_TODO.md`](kaggle_submissions/evidence/EVIDENCE_TODO.md)

**Data:** selective ~880 MB → `data/raw/` (skip `snapshots/` ~21 GB). See [README §2.4](README.md#24-competition-data--required-team).

---

## Scoreboard (G.1–G.6)

| ID | Component | Marks | Status | What's pending |
|---|---|---|---|---|
| G.1 | Competition understanding + setup | 5 | 🟡 | Re-check live Kaggle Overview/Rules |
| G.2 | Data/env + baseline | 5 | 🟢 0.12 | Evidence screenshot ✅ |
| G.3 | Experiments | 5 | 🟡 LB **0.13** | retrieval_v2 errored (no score); retry minimal zip |
| G.4 | Kaggle tracking | 5 | 🟡 | Log retrieval score when posted |
| G.5 | Report + presentation | 5 | ⚪ | `reports/report.md` + slides |
| G.6 | Ranking vs baseline | 10 | ⚪ | Final best vs 0.12 |
| | **Total** | **35** | | |

---

## Kaggle submits

After each score: update this table + [README §0.1](README.md#01-kaggle--team-submit--update-status) + `experiment_log.csv` + `EVIDENCE_TODO.md`. **1 submit / day.**

| Folder | Score | Built by | Submitted by | Date | Notes |
|---|---|---|---|---|---|
| `phase1_baseline/` | **0.12** | Sneha | Ritika | Oct 27 | do not resubmit |
| `phase2_prompting_v1/` | 0.06 | Sneha | Ritika | Oct 28 | do not resubmit |
| `phase2_fast_v1/` | **0.12** | Sneha | Sneha | Oct 29–30 | do not resubmit |
| `phase2_fast_v2/` | 0.08 | Sneha | Sneha | Oct 30 | do not resubmit |
| `phase2_fast_v3/` | **0.13** | Sneha | Sneha | Oct 31 | ref 57859685 |
| `phase2_fast_v4/` | **0.13** | Sneha | Sneha | Nov 2 | tied v3 |
| `phase2_fast_v5/` | — | Sneha + Ritika | pending | — | dry-run 4/5; upload if 14371 PASS |
| `phase2_retrieval_v2/` | — (error) | Sneha | Sneha | Nov 5 | ref 58015858 Notebook Threw Exception; retry after UTC reset |
| `phase2_multagent_v1/` | — | Sneha | pending | — | architecture complete; dry-run pending |
| `phase2_ritika_names_first_v1/` | pending | Ritika | Ritika | Nov 4 | ref 57992173; dry-run 4/5; Ritika arch 1 |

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

1. **retrieval_v2** ref 58015858 errored → resubmit minimal `submission.zip` after daily reset (~4pm PST)
2. **fast_v5** → zip only if **14371 PASS**
3. **multagent_v1** dry-run → zip only if ≥ 4/5
4. Do **not** re-upload scored folders through fast_v4
