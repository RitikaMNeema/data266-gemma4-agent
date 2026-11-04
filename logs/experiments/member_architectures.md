# Member architectures (course: 2–3 each)

Each member must **design and build** 2–3 distinct agent architectures.  
"Built" = you designed the prompt/config/tools.  "Ran/submitted" = you executed someone else's agent on Kaggle.

---

## Table 1 — All agent architectures (what was tried and why)

| Agent | Architecture | What changed vs baseline | Hypothesis / why | Result | Built by | Ran by |
|---|---|---|---|---|---|---|
| `phase1_baseline` | **Minimal baseline** — bare prompt, 6 core tools, default budget | Reference setup: `run_command`, `read_file`, `edit_file`, `get_status`, `submit_patch` | Establish a floor score before any optimization | **LB 0.12** | Sneha | Ritika |
| `phase2_prompting_v1` | **Structured CoT prompt** — plan–act–verify loop, 28 calls / 5 min / 60 turns | Added explicit reasoning steps: plan → act → verify before submit | Structured reasoning should localize bugs better | LB 0.06 ❌ hurt | Sneha | Ritika |
| `phase2_fast_v1` | **Fast loop v1** — tight loop, one targeted test, thinking budget 512 | Cut verbose CoT; one `search_similar_code`, one edit, one test | Finish tasks inside 5 min without reasoning overhead | LB 0.12 (tied baseline) | Sneha | Sneha |
| `phase2_fast_v2` | **Fast loop + hard call cap** — max 15 tool calls | Same as fast_v1 but hard-capped at 15 calls to force early submit | Eliminate looping behavior by cutting budget | LB 0.08 ❌ too tight | Sneha | Sneha |
| `phase2_fast_v3` | **Fast loop + extended time** — session 5 → 6 min | One extra minute; same call budget (30) | Some tasks die exactly at 5 min cutoff; extra minute lets them finish | **LB 0.13** ✅ best score | Sneha | Sneha |
| `phase2_fast_v4` | **Fast loop + patch hygiene** — removed `write_file`, alias/may_v1 prompt | No `write_file` tool; stricter patch instructions | Cleaner patches; `write_file` caused partial overwrites | LB 0.13 (tied v3) | Sneha | Sneha |
| `phase2_fast_v5` | **Correctness gate** — hard 4-file alias gate + field_alias schema fix | `submit_patch` blocked unless `git diff` shows ≥ 4 files changed; explicit `field_alias` property added to `v2.py` path | Root cause of task 14371: model submits after editing only `params.py`; schema tests also fail without `field_alias` | dry-run 4/5; **14371 pending** | Sneha + Ritika | Ritika |
| `phase2_retrieval_v2` | **Graph retrieval** — re-enabled graph search tools + HARD STOP gate | Added `get_code_neighbors`, `search_similar_code`, `get_code_subgraph`; HARD STOP = cannot submit partial patch | Graph tools help model find correct files without guessing file paths | dry-run 4/5; pending LB | Sneha | Sneha |
| `phase2_multagent_v1` | **Multi-agent** — read-only analyzer agent + coder agent | Analyzer diagnoses without shell access; coder implements fix | Separate diagnosis from implementation reduces hallucinated edits | scaffold only; not submitted | Sneha | — |

---

## Table 2 — Member arch tracker

**Arch 1/2/3** = architectures you personally **designed** (not just ran). Fill in after you build your agent.

| Member | Arch 1 | Arch 2 | Arch 3 | Notes |
|---|---|---|---|---|
| Sneha Singh | Prompting strategy (`prompting_v1`) | Fast loop + time budget (`fast_v3`) | Graph retrieval (`retrieval_v2`) | Built all 9 agents above |
| Ritika Mukesh Neema | Correctness gate (`fast_v5`, continuing from Sneha) | | | Submitted baseline + prompting_v1; running fast_v5 |
| Ameya Satish Khond | | | | |
| Centhurvelan Ramalingam Sakthivel | | | | |
| Naga Sai Haritha Gottumukkala | | | | |
| Prathmesh Mankar | | | | |
| Rajesh Paruchuri | | | | |
| Tejas Nandkishor Sawant | | | | |

---

## Open strategies — pick one (not yet explored)

| Strategy | Scaffold available | Description |
|---|---|---|
| **LoRA fine-tuning** | `experiments/lora/` | Fine-tune on SWE-bench patches; weights gitignored |
| **Multi-agent (coder+analyzer)** | `phase2_multagent_v1/` | Finish scaffold; analyzer reads-only, coder edits |
| **Static analysis pass** | — | Add lint/type-check tool; agent fixes errors before submit |
| **Patch verification loop** | — | Agent re-runs failing tests after each edit; loops until green |
| **Different budget** | `experiments/budgets/` | Try 7 min / 25 calls or other combos not yet scored |

---

*Submit steps: `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`*
