# Member architectures (course: 2–3 each)

Each member must **design and build** 2–3 distinct agent architectures. "Built" = you designed the prompt/config/tools. "Ran" = you executed someone else's agent on Kaggle.

---

## Strategies already taken — do NOT duplicate

| Strategy | Folder | Score | Key design decision |
|---|---|---|---|
| Minimal prompt + tools | `phase1_baseline/` | **0.12** | Reference baseline |
| Plan–act–verify prompt | `phase2_prompting_v1/` | 0.06 | Structured CoT; hurt performance |
| Fast loop + time budget | `phase2_fast_v1/` | **0.12** | 5 min / 28 calls; one targeted test |
| Fast loop + call cap | `phase2_fast_v2/` | 0.08 | 15-call hard cap; too tight |
| Fast loop + 6 min | `phase2_fast_v3/` | **0.13** | Extra minute lifted stuck tasks |
| Fast loop + no write_file | `phase2_fast_v4/` | **0.13** | Cleaner patch; tied v3 |
| Fast loop + alias gate + schema fix | `phase2_fast_v5/` | dry-run 4/5 | Hard 4-file gate; field_alias fix |
| Fast loop + graph retrieval | `phase2_retrieval_v2/` | dry-run 4/5 | Re-enabled graph search tools |

## Open strategies — pick one

- **LoRA fine-tuning** — scaffold exists: `experiments/lora/` — train on SWE-bench patches
- **Multi-agent** — scaffold exists: `phase2_multagent_v1/` — read-only analyzer + coder agent
- **Different tool set** — e.g. add static analysis, remove shell, add search-first pass
- **Budget tuning** — different call/time combos not yet tried (e.g. 7 min / 25 calls)
- **Patch verification loop** — agent re-runs tests after each edit, loops until green

---

## Template — copy this for your section

```
## [Your Full Name]

| | Detail |
|---|---|
| **Arch 1 — name** | Folder: `phase2_xxx/` |
| Strategy | What you changed vs baseline |
| Design decision | Why you made this choice |
| Result | Score or dry-run result |
| **Arch 2 — name** | Folder: `phase2_xxx/` |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 3 — name** | Folder: `phase2_xxx/` |
| Strategy | |
| Design decision | |
| Result | |

**Built by me:** list folders you designed from scratch  
**Ran / submitted:** list folders you only executed on Kaggle
```

---

## Sneha Singh

| | Detail |
|---|---|
| **Arch 1 — Fast loop (time budget)** | Folders: `phase2_fast_v1/` → `phase2_fast_v3/` |
| Strategy | Short agent loop; one targeted test; time budget 5 → 6 min |
| Design decision | Baseline prompt was slow; cutting to tight loop + extra minute lifted stuck tasks |
| Result | fast_v3 **LB 0.13** (best score); fast_v1 0.12; fast_v2 0.08 (cap too tight) |
| **Arch 2 — Fast loop v5 (alias gate + schema fix)** | Folder: `phase2_fast_v5/` |
| Strategy | Hard 4-file alias gate: forbid `submit_patch` unless `git diff --name-only` ≥ 4 files; `field_alias` schema title fix in `v2.py` |
| Design decision | Root cause of task 14371 failure: model submits after editing only `params.py`; schema tests also fail without `field_alias` property |
| Result | Dry-run 4/5; 14371 still fails (field_alias fix added to prompt); pending LB upload |
| **Arch 3 — Retrieval (graph tools)** | Folder: `phase2_retrieval_v2/` |
| Strategy | Re-enabled graph search tools (`get_code_neighbors`, `search_similar_code`, `get_code_subgraph`); HARD STOP gate added |
| Design decision | Graph tools help model find correct files without guessing; HARD STOP prevents params-only partial patches |
| Result | Dry-run 4/5; 14371 still params-only; prompt hardened; pending LB upload |

**Built by me:** `phase1_baseline/`, `phase2_prompting_v1/`, `phase2_fast_v1/`, `phase2_fast_v2/`, `phase2_fast_v3/`, `phase2_fast_v4/`, `phase2_fast_v5/`, `phase2_retrieval_v2/`, `phase2_multagent_v1/` (scaffold)  
**Ran / submitted:** fast_v1 → fast_v4 (self-submitted on Kaggle)

---

## Ritika Mukesh Neema

| | Detail |
|---|---|
| **Arch 1 — Fast loop v5 (continuing Sneha's work)** | Folder: `phase2_fast_v5/` |
| Strategy | Sneha built v5 (alias gate + field_alias fix); Ritika running dry-run → LB upload |
| Design decision | Taking over from Sneha's dry-run 4/5 state; goal: confirm 14371 PASS then submit |
| Result | In progress — dry-run pending |
| **Arch 2** | |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 3** | |
| Strategy | |
| Design decision | |
| Result | |

**Built by me:** *(fill in your own agents)*  
**Ran / submitted:** `phase1_baseline/` (Oct 27), `phase2_prompting_v1/` (Oct 28) — both built by Sneha; `phase2_fast_v5/` (in progress)

---

## Ameya Satish Khond

| | Detail |
|---|---|
| **Arch 1 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 2 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 3 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |

**Built by me:**  
**Ran / submitted:**

---

## Centhurvelan Ramalingam Sakthivel

| | Detail |
|---|---|
| **Arch 1 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 2 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |

**Built by me:**  
**Ran / submitted:**

---

## Naga Sai Haritha Gottumukkala

| | Detail |
|---|---|
| **Arch 1 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 2 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |

**Built by me:**  
**Ran / submitted:**

---

## Prathmesh Mankar

| | Detail |
|---|---|
| **Arch 1 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 2 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |

**Built by me:**  
**Ran / submitted:**

---

## Rajesh Paruchuri

| | Detail |
|---|---|
| **Arch 1 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 2 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |

**Built by me:**  
**Ran / submitted:**

---

## Tejas Nandkishor Sawant

| | Detail |
|---|---|
| **Arch 1 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |
| **Arch 2 — name** | Folder: |
| Strategy | |
| Design decision | |
| Result | |

**Built by me:**  
**Ran / submitted:**

---

*Submit steps: `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`*
