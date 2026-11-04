# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## Submissions screenshot
`kaggle_submissions_all_nov4.webp` — covers all 6 submitted phases ✅

## One notebook, multiple versions
All dry-runs use the same Kaggle notebook. Each agent run = one **version**.
Notebook base URL: `kaggle.com/code/snehasingh21/group4-kaggle-5task-dryrun/versions`

| Submit | Score | Screenshot | Kaggle version URL |
|---|---|---|---|
| phase1_baseline | 0.12 | ✅ all_nov4.webp | — (zip submit, no notebook run) |
| phase2_prompting_v1 | 0.06 | ✅ all_nov4.webp | — (zip submit, no notebook run) |
| phase2_fast_v1 | 0.12 | ✅ all_nov4.webp | — (zip submit, no notebook run) |
| phase2_fast_v2 | 0.08 | ✅ all_nov4.webp | — (zip submit, no notebook run) |
| phase2_fast_v3 | 0.13 | ✅ all_nov4.webp | ref 57859685 — add notebook version URL |
| phase2_fast_v4 | 0.13 | ✅ all_nov4.webp | add version URL here |
| phase2_fast_v5 | TBD | ⏳ after run | add version URL after Kaggle run |
| phase2_retrieval_v2 | TBD | ⏳ after run | add version URL after Kaggle run |

## What to do after each Kaggle dry-run
1. Run notebook on Kaggle → Save Version
2. Versions tab → copy that version's URL
   e.g. `kaggle.com/code/snehasingh21/group4-kaggle-5task-dryrun/versions/52`
3. Paste URL in table above for that agent
4. Log result in `logs/experiments/experiment_log.csv`
5. Commit + push both files
