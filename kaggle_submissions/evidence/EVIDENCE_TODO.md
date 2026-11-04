# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## Submissions screenshot
`kaggle_submissions_all_nov4.webp` — covers all 6 submitted phases ✅

## One notebook, multiple versions
All dry-runs (fast_v3 → v5, retrieval_v2, chase/fixfeed fixes) use the **same** Kaggle notebook.  
Each agent experiment = one **Save Version** of that notebook — not a separate Kaggle notebook per agent.

**Canonical notebook:**  
https://www.kaggle.com/code/snehasjsu/gemma-notebook

| Submit | Score | Screenshot | Dry-run note / version URL |
|---|---|---|---|
| phase1_baseline | 0.12 | ✅ all_nov4.webp | — (zip submit only) |
| phase2_prompting_v1 | 0.06 | ✅ all_nov4.webp | — (zip submit only) |
| phase2_fast_v1 | 0.12 | ✅ all_nov4.webp | — (zip submit only) |
| phase2_fast_v2 | 0.08 | ✅ all_nov4.webp | — (zip submit only) |
| phase2_fast_v3 | 0.13 | ✅ all_nov4.webp | LB ref 57859685; dry-runs on gemma-notebook versions |
| phase2_fast_v4 | 0.13 | ✅ all_nov4.webp | dry-runs on gemma-notebook versions |
| phase2_fast_v5 | TBD | ⏳ after GPU + run | paste version URL after Save Version |
| phase2_retrieval_v2 | TBD | ⏳ lab only so far | dry-runs on gemma-notebook versions (no graph in final path) |

## What to do after each Kaggle dry-run
1. Edit/run **gemma-notebook** on Kaggle → **Save Version**
2. Open **Versions** → copy that version’s URL, e.g.  
   `https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/52`
3. Paste the URL in the table row for that agent
4. Log result in `logs/experiments/experiment_log.csv`
5. Commit + push

Do **not** create a new Kaggle notebook per agent — keep using `gemma-notebook`.
