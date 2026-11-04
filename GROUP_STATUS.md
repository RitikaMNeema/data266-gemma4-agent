# Group 4 — Master Plan & Status

**Repo:** https://github.com/RitikaMNeema/data266-gemma4-agent  
**Course:** DATA 266 Fall 2026 · 35 marks (G.1–G.6)  
**Competition:** [Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Final Kaggle deadline:** Dec 2, 2026 · **Course baseline target:** Nov 1, 2026  
**Last updated:** 2026-11-04  

> **How to use:** Live project status only. Experiment history → `logs/experiments/experiment_log.csv`. Timeline / phase plan → [`PROJECT_PLAN.md`](PROJECT_PLAN.md). Roles rotate.

> **IMPORTANT — team download Kaggle dataset:** Full set is **~20–21 GB** (includes `snapshots/`). Team standard: **selective ~880 MB** → `data/raw/` (skip `snapshots/`). See [README §2.4](README.md#24-competition-data--required-team).

---

## Scoreboard (course rubric)

| ID | Component | Marks | Status | What's pending |
|---|---|---|---|---|
| G.1 | Competition understanding + setup | 5 | 🟡 Almost done | Re-check live Kaggle Overview/Rules before first submit |
| G.2 | Data/env + baseline modeling | 5 | 🟢 Baseline scored | Combined submissions screenshot in evidence ✅ |
| G.3 | Model/agent improvement + experiments | 5 | 🟡 v3/v4 tied 0.13 | Need a lift above 0.13. retrieval_v2 / fast_v5 dry-run 4/5 (14371 still fails). |
| G.4 | Kaggle submission + performance tracking | 5 | 🟡 Scores logged | LB best **0.13** (v3=v4). Next zip only if dry-run clearly better. |
| G.5 | Final analysis + presentation | 5 | ⚪ Not started | Fill `reports/report.md` + slides (Phase 4–5) |
| G.6 | Class ranking + improvement vs baseline | 10 | ⚪ Not started | Needs baseline + best Kaggle scores |
| | **Total** | **35** | | |

Legend: 🟢 Done · 🟡 Partial · ⚪ Not started

---

## Kaggle — submit then update this file

Local work alone does **not** finish G.2 / G.4. After every Kaggle upload, update **this file** + README score log.

| Step | Action | Link / path |
|---|---|---|
| 1 | Accept rules | https://www.kaggle.com/competitions/gemma-4-developer-agent/rules |
| 2 | Zip a phase folder | `kaggle_submissions/phase1_baseline/` or `phase2_*/` |
| 3 | Upload (1 / day) | Competition → Submit · or CLI in [README §0.1](README.md#01-kaggle--team-submit--update-status) |
| 4 | Wait for score | Competition → Submissions |
| 5 | Update **GROUP_STATUS** (this file) | Scoreboard + submit table + What’s pending |
| 6 | Update README score log | [README §0.1](README.md#01-kaggle--team-submit--update-status) |
| 7 | Log CSV + evidence | `logs/experiments/experiment_log.csv` · `evidence/EVIDENCE_TODO.md` |

| Submit by | Folder | Done? | Score | Built by | Submitted by / date | Updated? |
|---|---|---|---|---|---|---|
| **Nov 1** | `phase1_baseline/` | ☑ | 0.12 | Sneha | Ritika / Oct 27 | ☑ |
| **Oct 28** | `phase2_prompting_v1/` | ☑ do not resubmit | 0.06 | Sneha | Ritika / Oct 28 | ☑ |
| **Oct 29–30** | `phase2_fast_v1/` | ☑ do not resubmit | 0.12 | Sneha | Sneha / Oct 29–30 | ☑ |
| **Oct 30** | `phase2_fast_v2/` | ☑ do not resubmit | 0.08 | Sneha | Sneha / Oct 30 | ☑ |
| **Oct 31** | `phase2_fast_v3/` | ☑ | **0.13** | Sneha | Sneha / Oct 31 — ref 57859685 | ☑ |
| **Nov 2** | `phase2_fast_v4/` | ☑ | **0.13** | Sneha | Sneha / Nov 2 — tied v3 | ☑ |
| **pending** | `phase2_fast_v5/` | ☐ after GPU dry-run 5/5 | — | Sneha + Ritika | dry-run 4/5; 14371 needs PASS | ☐ |
| **pending** | `phase2_retrieval_v2/` | ☐ after dry-run 5/5 | — | Sneha | dry-run 4/5; 14371 params-only | ☐ |
| **hold** | `phase2_multagent_v1/` | ☐ after score > 0.13 | — | Sneha | role-split cleaned; dry-run pending | ☐ |

---

## Phase status

| Phase | Window | Status | What's pending |
|---|---|---|---|
| **0** Proposal | submitted | 🟢 Done | — |
| **1** Setup + baseline | Oct 26 – Nov 1 | 🟢 Scored 0.12 | — |
| **2** Experiments | Nov 2 – Nov 15 | 🟡 LB best **0.13** | Lift above 0.13 (v5 / retrieval / multi) |
| **3** Merge + analysis | Nov 16 – Nov 25 | ⚪ Not started | Best scorer; error analysis; team merger |
| **4** Final package | Nov 26 – Dec 2 | ⚪ Not started | Final submit; fill report |
| **5** Present + peer review | Early Dec | ⚪ Not started | Slides + peer forms |

Full phase checklists → [`PROJECT_PLAN.md`](PROJECT_PLAN.md)

### Phase 2 agents (summary)

| Task | Folder | Status |
|---|---|---|
| Prompting | `phase2_prompting_v1/` | 🟢 0.06 — do not resubmit |
| Fast v1–v4 | `phase2_fast_v1/` … `v4/` | 🟢 best **0.13** — do not resubmit |
| Fast v5 | `phase2_fast_v5/` | 🟡 dry-run 4/5 — upload only if 14371 PASS |
| Retrieval | `phase2_retrieval_v2/` | 🟡 dry-run 4/5 |
| Multi-agent | `phase2_multagent_v1/` | 🟡 role-split; dry-run pending |
| LoRA | `experiments/lora/` | ⚪ scaffold only |

---

## Member architecture tracker (course: 2–3 each)

Detail board: [`logs/experiments/member_architectures.md`](logs/experiments/member_architectures.md)

| Member | Arch 1 | Arch 2 | Arch 3 | Submitted? |
|---|---|---|---|---|
| Ameya Satish Khond | | | | |
| Centhurvelan Ramalingam Sakthivel | | | | |
| Naga Sai Haritha Gottumukkala | | | | |
| Prathmesh Mankar | | | | |
| Rajesh Paruchuri | | | | |
| Ritika Mukesh Neema | Correctness gate (shared): `phase2_fast_v5/` dry-run / iterate | | | Shared with Sneha; GPU pending |
| Sneha Singh | Fast loop: `phase2_fast_v1`→`v4` (**0.13**) | Correctness gate (shared): `phase2_fast_v5/` build | Retrieval + multi-agent scaffold | v3/v4 ✅; v5/retrieval pending |
| Tejas Nandkishor Sawant | | | | |

---

## Current focus (next 3 actions)

1. **fast_v5** — dry-run on Kaggle (`SUBMISSION = 'phase2_fast_v5'`). Upload zip **only if `14371` PASS**.
2. **retrieval_v2** — re-run after GPU quota; upload only if 5/5.
3. **Do not re-upload** scored folders through fast_v4 (0.13).

**Onboarding:** [README — Setup](README.md#20-first-time-setup-new-teammate) · [Kaggle §0.1](README.md#01-kaggle--team-submit--update-status)
