# Project Plan — Group 4 Gemma 4 Agent

**Architecture (follow this):** see [README — Architecture](README.md#architecture) — one full-project ADK design; phases only fill it in.

**Live checkboxes:** [`GROUP_STATUS.md`](GROUP_STATUS.md)  
**Report stub:** [`reports/report.md`](reports/report.md)  
**Phase 2 research:** [`reference_docs/phase2_research_brief.md`](reference_docs/phase2_research_brief.md)  
**Team setup:** [README — Team setup](README.md#team-setup-clone--run)

Roles rotate. Phases = timeline. One notebook: `notebooks/group4_gemma4_agent.ipynb` with `## Phase N` headers (no `phase1/` folders).

---

## Phase 0 — Proposal ✅ DONE

- One-page abstract submitted; archived under `reference_docs/proposal/`

---

## Phase 1 — Setup + baseline (G.1 + G.2) · Oct 26 – Nov 1 · LOCAL DONE

| Must do | Status |
|---|---|
| Competition notes | Done |
| Data (selective, no snapshots) + 97/32 split | Done |
| Minimal baseline agent + `kaggle_submissions/phase1_baseline/` | Done |
| **Zip folder → Kaggle upload + log score** | **Deferred — do by Nov 1** |

Handoff: [`kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`](kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md) · folder map: [`kaggle_submissions/README.md`](kaggle_submissions/README.md)

**Exit:** first official baseline score on Kaggle (G.6 reference).

---

## Phase 2 — Experiments (G.3 + G.4) · Nov 2 – Nov 15 · LOCAL DONE

**Goal:** Beat the Phase 1 baseline with controlled changes. Compare ≥2 strategies. Submit **Nov 2 / 9 / 15**.

| # | Work | Folder / files | Local status | Exit criteria |
|---|---|---|---|---|
| 2.1 | **Prompting** — localize → reproduce → minimal patch → short verify → `submit_patch` | `kaggle_submissions/phase2_prompting_v1/` | Done | Zip folder; optional Kaggle submit |
| 2.2 | **Budgets** — ~5 min/task, ~24–28 tool calls; one knob per run | `experiments/budgets/` → copy into a phase2 folder | Done | No full-run timeout; score logged |
| 2.3 | **Retrieval** — graph tools + prompt how to use them | `kaggle_submissions/phase2_retrieval_v1/` | Done | Compared vs prompting-only |
| 2.4 | **Tools / sub-agent** — analyzer (read-only) + coder | `kaggle_submissions/phase2_multagent_v1/` | Done | Second strategy for G.3 |
| 2.5 | **LoRA last** (optional) | `experiments/lora/` | Scaffold only | Optional adapters later |
| 2.6 | **Course hygiene** — Kaggle submits Nov 2 / 9 / 15; member architectures; experiment log | `logs/experiments/`, README score table, `kaggle_submissions/evidence/` screenshots | Templates ready | Log + screenshots after submits |

### What NOT to do in Phase 2

- Skip straight to LoRA  
- Change five things in one submit  
- Require full 21 GB snapshots unless building a local pass/fail harness  

**Exit:** ≥2 strategies compared with numbers; submits on Nov 2 / 9 / 15; log complete for this window.  
**Local exit met** — see [`GROUP_STATUS.md`](GROUP_STATUS.md) Phase 2 table. Kaggle scores still open.

---

## Phase 3 — Merge + error analysis (G.3 + G.4) · Nov 16 – Nov 25

| Must do | Exit criteria |
|---|---|
| Pick best pieces from Phase 2 into one agent | Merged config under `agent/` (or updated baseline path) |
| Error taxonomy (localization / bad edit / fail tests / timeout) | `logs/experiments/error_analysis.md` |
| **Write ≥1 failed approach** (required for full G.3) | `logs/experiments/failed_approach.md` *(stub written)* |
| Keep submitting; finalize Kaggle team by **Nov 25** | Evidence + team merger done |

**Exit:** one candidate agent + failed-approach write-up + team locked on Kaggle.  
After Kaggle scores: promote the best of prompting / retrieval / multi-agent into a merge candidate.

---

## Phase 4 — Final package (G.5 + G.6) · Nov 26 – Dec 2

| Must do | Exit criteria |
|---|---|
| Final tune + submit before Dec 2 | Best folder zipped + uploaded; ≤2 final picks if allowed |
| Record best score vs Phase 1 baseline | Evidence in `kaggle_submissions/evidence/` |
| **Fill** [`reports/report.md`](reports/report.md) | Methods, results, contribution table, lessons |
| Reproducibility (how to zip phase folders) | Documented in `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md` / README |

**Exit:** final Kaggle result + completed report markdown (export PDF if course requires).

---

## Phase 5 — Present + peer review (G.5) · Early Dec

| Must do | Exit criteria |
|---|---|
| Slides / demo (create when needed — no fixed folder) | All members participate |
| Peer review forms | All forms submitted |

**Exit:** presentation delivered + peer reviews filed.

---

## Rubric map

| Code | Marks | Main phases |
|---|---|---|
| G.1 Understanding + setup | 5 | 1 |
| G.2 Data + baseline | 5 | 1 (+ baseline score) |
| G.3 Experiments + failed approach | 5 | 2–3 |
| G.4 Submit tracking | 5 | 1–4 |
| G.5 Report + presentation | 5 | 4–5 |
| G.6 Ranking + improvement vs baseline | 10 | 1 baseline → 4 best |
