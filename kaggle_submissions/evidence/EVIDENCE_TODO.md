# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## Submissions screenshot
`kaggle_submissions_all_nov4.webp` — covers all submitted phases ✅

## One notebook, multiple versions
All dry-runs use the **same** Kaggle notebook. Each experiment = one **Save Version**.

**Canonical notebook:** https://www.kaggle.com/code/snehasjsu/gemma-notebook  

Version URL pattern: `https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/<N>`

---

## Fast agent line — which version did what

| Agent | LB score | What changed | Dry-run / outcome | Kaggle notebook version URL |
|---|---|---|---|---|
| `phase2_fast_v1` | **0.12** | Short loop, think 512 | Tied baseline | — (zip; paste dry-run ver if any) |
| `phase2_fast_v2` | **0.08** | Tool calls **30 → 15** | Cap too tight; do not resubmit | — |
| `phase2_fast_v3` | **0.13** | Session **5 → 6 min** (ref 57859685) | New LB best | paste `.../versions/N` |
| `phase2_fast_v4` | **0.13** | No `write_file` + stronger alias/may_v1 prompt; still **6m/30** | Tied v3; dry-run often 3/5 easy PASS | paste `.../versions/N` |
| `phase2_fast_v5` | TBD | Alias **4-file** gate + think **256** + **32** calls + `field_alias` schema fix; no graph | Lab: often 4/5; `14371` not fully PASS yet; GPU quota then re-run | paste after next Save Version |

### Fast_v5 dry-run iterations (same gemma-notebook, successive Saves)
| Lab label | What we tried | Result (approx) |
|---|---|---|
| v5 / alias gate | Force 4-file Path C | 4/5; 14371 incomplete or wrong |
| v5b | EOF-only `get_validation_alias` | Avoided import blow-up; still incomplete |
| v5c–f | Stop-rule / file order / None semantics | 4 files sometimes; schema still red |
| **v5g (current)** | Add **`field_alias`** in `get_schema_from_model_field`; Path D never edit `v1.py`; dry-run 9 min | **Pending GPU quota** — next run |

---

## Other agents (same notebook when dry-run)

| Agent | LB score | What it is | Note |
|---|---|---|---|
| phase1_baseline | 0.12 | Baseline zip | No dry-run notebook required |
| phase2_prompting_v1 | 0.06 | Plan–act–verify | Do not resubmit |
| phase2_retrieval_v2 | — | Started as graph tools → **disabled**; became fast-like cookbook | Dry-runs on gemma-notebook; **not** preferred next zip vs fast_v5 |
| phase2_multagent_v1 | — | Hold | After LB > 0.13 |

---

## After each Kaggle dry-run
1. Run **gemma-notebook** → **Save Version**
2. Versions → copy URL → paste in the Fast agent table above
3. Log `logs/experiments/experiment_log.csv`
4. Commit + push

Do **not** create a new Kaggle notebook per agent.
