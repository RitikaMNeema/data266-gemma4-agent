# Member Architectures

Each member must design and build **2–3 distinct agent architectures**.  
For scores and submission status → `GROUP_STATUS.md`  
For evidence and Kaggle links → `kaggle_submissions/evidence/EVIDENCE_TODO.md`

---

## Reference baseline (starting point — not an architecture)

`phase1_baseline/` — minimal prompt + 6 core tools (`run_command`, `read_file`, `edit_file`, `get_status`, `submit_patch`). Score: **0.12**. All new architectures build on top of this.

---

## Architecture types tried — DO NOT duplicate these

| # | Architecture type | Agents / variants | Core design decision | Why this approach | Owner |
|---|---|---|---|---|---|
| 1 | **Structured CoT prompt** | `phase2_prompting_v1` | Add explicit plan→act→verify reasoning steps before every edit | Hypothesis: structured reasoning improves bug localization | Sneha |
| 2 | **Fast loop — budget tuning** | `phase2_fast_v1` → `phase2_fast_v4` | Tight agent loop; tune time (5→6 min) and call (15→30) budget; one targeted test per task | Cut reasoning overhead; finish tasks before timeout | Sneha |
| 3 | **Correctness gate** | `phase2_fast_v5` | Hard rule: `submit_patch` blocked unless `git diff` shows ≥ 4 files changed; explicit `field_alias` schema fix in prompt | Root cause of task failures = model submits partial patches; gate forces complete fix | Sneha + Ritika |
| 4 | **Graph retrieval** | `phase2_retrieval_v2` | Re-enable graph search tools (`get_code_neighbors`, `search_similar_code`, `get_code_subgraph`) + HARD STOP gate | Model guesses wrong file paths; graph tools provide structural context for accurate file location | Sneha |
| 5 | **Multi-agent** | `phase2_multagent_v1` | Two agents: read-only analyzer diagnoses the bug; coder agent implements the fix | Separate diagnosis from implementation to reduce hallucinated edits | Sneha (scaffold only) |

---

## Architecture types open — pick one

| # | Architecture type | Description | Scaffold |
|---|---|---|---|
| A | **LoRA fine-tuning** | Fine-tune model weights on SWE-bench patch data; adapter-only training | `experiments/lora/` (stub exists) |
| B | **Multi-agent (finish scaffold)** | Complete `phase2_multagent_v1/` — analyzer reads only, coder edits | `phase2_multagent_v1/` |
| C | **Static analysis pass** | Add lint/type-check tool; agent fixes all errors before submit | None — build from fast loop base |
| D | **Patch verification loop** | Agent re-runs failing tests after each edit; loops until green or budget exhausted | None — build from fast loop base |
| E | **Budget experiment** | Systematic time/call combos not yet scored (e.g. 7 min / 25 calls) | `experiments/budgets/` |

---

## Member → architecture ownership

Fill in your row after you build your agent. One architecture type per column.

| Member | Arch 1 | Arch 2 | Arch 3 |
|---|---|---|---|
| **Sneha Singh** | Structured CoT prompt (`prompting_v1`) | Fast loop budget tuning (`fast_v1`→`fast_v4`) | Graph retrieval (`retrieval_v2`) |
| **Ritika Mukesh Neema** | Correctness gate (`fast_v5`) | | |
| Ameya Satish Khond | | | |
| Centhurvelan Ramalingam Sakthivel | | | |
| Naga Sai Haritha Gottumukkala | | | |
| Prathmesh Mankar | | | |
| Rajesh Paruchuri | | | |
| Tejas Nandkishor Sawant | | | |

---

## How to add your architecture

1. Pick one open type from the table above (A–E)
2. Create folder: `kaggle_submissions/phase2_<yourname>_v1/`
3. Copy nearest existing agent as base (e.g. `phase2_fast_v4/`)
4. Change the design decision — document **what** and **why** in `NOTES.md` inside your folder
5. Add a row to "Architecture types tried" above
6. Fill your row in the member table above
7. Run dry-run notebook → submit → record score in `GROUP_STATUS.md`
