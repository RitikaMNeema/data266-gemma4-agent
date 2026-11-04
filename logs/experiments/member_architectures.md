# Member Architectures

Each member must design and build **2–3 distinct agent architectures**.  
For scores and submission status → `GROUP_STATUS.md`  
For evidence and Kaggle links → `kaggle_submissions/evidence/EVIDENCE_TODO.md`

---

## Reference baseline (starting point — not an architecture)

`phase1_baseline/` — minimal prompt + 6 core tools (`run_command`, `read_file`, `edit_file`, `get_status`, `submit_patch`). Score: **0.12**. All new architectures build on top of this.

---

## Architecture types tried — DO NOT duplicate these

| # | Architecture type | Agents / variants | Core design decision | Why this approach | Key components | Owner |
|---|---|---|---|---|---|---|
| 1 | **Structured CoT prompt** | `phase2_prompting_v1` | Add explicit plan→act→verify reasoning steps before every edit | Hypothesis: structured reasoning improves bug localization | Custom prompt with reasoning chain; 28 calls / 5 min / 60 turns | Sneha |
| 2 | **Fast loop — budget tuning** | `phase2_fast_v1` → `phase2_fast_v4` | Tight agent loop; tune time (5→6 min) and call (15→30) budget; one targeted test per task | Cut reasoning overhead; finish tasks before timeout; extra minute rescues tasks that die at cutoff | Short prompt; `thinking=512`; 6 min / 30 calls; no `write_file`; alias-aware patch instructions | Sneha |
| 3 | **Correctness gate** | `phase2_fast_v5` | Hard rule: `submit_patch` blocked unless `git diff` shows ≥ 4 files changed; explicit `field_alias` property fix added to prompt path | Model submits partial patches (params.py only); schema tests fail without `field_alias`; gate enforces complete fix | HARD STOP shell check in prompt; `field_alias` code block in Path C; `thinking=256` | Sneha + Ritika |
| 4 | **Graph retrieval** | `phase2_retrieval_v2` | Re-enable graph search tools alongside fast loop; HARD STOP gate prevents partial submit | Model guesses wrong file paths; graph tools give structural context (callers, neighbors, similar code) for accurate file location | `get_code_neighbors`, `search_similar_code`, `get_code_subgraph`; HARD STOP gate; 8 min / think 256 | Sneha |
| 5 | **Multi-agent** | `phase2_multagent_v1` | Two-agent pipeline: read-only analyzer diagnoses root cause; coder agent implements the patch | Separate diagnosis from implementation; analyzer cannot modify files so cannot introduce bugs during investigation | Agent 1: read-only tools only; Agent 2: edit tools; handoff via shared context | Sneha (scaffold only) |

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
