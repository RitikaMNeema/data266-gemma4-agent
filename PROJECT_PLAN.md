# Project Plan — Group 4 Gemma 4 Agent

**Architecture (follow this):** see README §3 — one full-project ADK design; phases only fill it in.

**Live checkboxes:** [`GROUP_STATUS.md`](GROUP_STATUS.md)  
**Report stub:** [`reports/report.md`](reports/report.md)  
**Phase 2 research:** [`docs/competition/phase2_research_brief.md`](docs/competition/phase2_research_brief.md)

Roles rotate. Phases = timeline. Notebooks stay flat (`01_…`, `02_…`); use `## Phase N` headers inside them.

---

## Phase 0 — Proposal ✅ DONE
- One-page abstract submitted; archived under `docs/proposal/`

---

## Phase 1 — Setup + baseline (G.1 + G.2) · Oct 26 – Nov 1 · LOCAL DONE

| Must do | Status |
|---|---|
| Competition notes | Done |
| Data (selective, no snapshots) + 97/32 split | Done |
| Minimal baseline agent + `submissions/dist/submission.zip` | Done |
| **Kaggle upload of that zip + log score** | **Deferred — do by Nov 1** |

Handoff: [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md)

**Exit:** first official baseline score on Kaggle (G.6 reference).

---

## Phase 2 — Experiments (G.3 + G.4) · Nov 2 – Nov 15

**Goal:** Beat the Phase 1 baseline with controlled changes. Compare ≥2 strategies. Submit weekly.

### What to do (in order)

| # | Work | Folder / files | Exit criteria |
|---|---|---|---|
| 2.1 | **Prompting** — localize → reproduce → minimal patch → short verify → `submit_patch`; no test edits; short tool output | `experiments/prompting/` → update `prompts/system.md` | New zip; log row; optional Kaggle submit |
| 2.2 | **Budgets** — ~5 min/task, ~24–28 tool calls; tune sampling; **one knob per run** | `eval_config.yaml`, `configs/sampling.yaml` | No full-run timeout; score logged |
| 2.3 | **Retrieval** — enable graph tools + prompt how to use them | `experiments/retrieval/`; tools in `agent.yaml` | Compared vs prompting-only |
| 2.4 | **Tools / sub-agent** — optional analyzer (read-only) + coder | `experiments/tools/`, `sub_agents/` | Second strategy for G.3 |
| 2.5 | **LoRA last** (optional) — only after loop is stable | `experiments/lora/` | Optional adapter zip |
| 2.6 | **Course hygiene** — weekly Kaggle submits; each member 2–3 architectures; experiment log | `logs/experiments/`, `submissions/evidence/` | Calendar + log filled |

### What NOT to do in Phase 2
- Skip straight to LoRA  
- Change five things in one submit  
- Require full 21 GB snapshots unless building a local pass/fail harness  

**Exit:** ≥2 strategies compared with numbers; weekly submit evidence; log complete for this window.

---

## Phase 3 — Merge + error analysis (G.3 + G.4) · Nov 16 – Nov 25

| Must do | Exit criteria |
|---|---|
| Pick best pieces from Phase 2 into one agent | Merged config under `agent/` (or updated baseline path) |
| Error taxonomy (localization / bad edit / fail tests / timeout) | `logs/experiments/error_analysis.md` |
| **Write ≥1 failed approach** (required for full G.3) | `logs/experiments/failed_approach.md` |
| Keep submitting; finalize Kaggle team by **Nov 25** | Evidence + team merger done |

**Exit:** one candidate agent + failed-approach write-up + team locked on Kaggle.

---

## Phase 4 — Final package (G.5 + G.6) · Nov 26 – Dec 2

| Must do | Exit criteria |
|---|---|
| Final tune + submit before Dec 2 | Best zip uploaded; ≤2 final picks if allowed |
| Record best score vs Phase 1 baseline | Evidence in `submissions/evidence/` |
| **Fill** [`reports/report.md`](reports/report.md) | Methods, results, contribution table, lessons |
| Reproducibility (how to rebuild zip) | Documented in report / README |

**Exit:** final Kaggle result + completed report markdown (export PDF if course requires).

---

## Phase 5 — Present + peer review (G.5) · Early Dec

| Must do | Exit criteria |
|---|---|
| Slides / demo (create when needed — no fixed folder) | All 8 members participate |
| Peer review forms (each rates other 7) | All forms submitted |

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
