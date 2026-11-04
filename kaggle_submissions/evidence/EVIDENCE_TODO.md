# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## Submissions screenshot
`kaggle_submissions_all_nov4.webp` — covers all submitted phases ✅

## One notebook, many Saves
All dry-runs use: **https://www.kaggle.com/code/snehasjsu/gemma-notebook**  

Each row below is a **build we gave you + a Kaggle run that day**.  
Version URL = same notebook + `/versions/<N>` (open **Versions**, match by **date/time**, paste `N`).

---

## Day-by-day: what we built / what you ran

| Date | Agent / build | What we shipped to run | What happened (from chat/logs) | Paste version URL |
|---|---|---|---|---|
| **Oct 29–30** | `fast_v1` | Shared notebook + fast agent | LB **0.12** (ref 57789284) | optional |
| **Oct 30** | `fast_v2` | 15-call cap zip | LB **0.08** | optional |
| **Oct 31** | `fast_v3` | 6 min zip | LB **0.13** (ref 57859685; scored Nov 2) | optional |
| **Nov 1** | `fast_v4` | Canonical 5-task dry-run notebook + env inject | Gold OK; **3/5 PASS** (11194, 13537, 14303); 5/5 clean | `.../gemma-notebook/versions/___` |
| **Nov 1** | `fast_v4` chase | Chase notebooks for 14371 / 14186 | 14371 PASS (inject); 14186 `PASS_formfeed_override` — **notebook-only**, not in zip | `.../versions/___` |
| **Nov 1–2** | `fast_v4` | LB `submission.zip` | Submitted Nov 2 → LB **0.13** (tied v3) | — (zip submit) |
| **Nov 3 AM** | `retrieval_v2` (+graph) | `group4_kaggle_5task_dryrun_retrieval_v2` | **1/5** — graph burned budget | `.../versions/___` |
| **Nov 3 AM** | `retrieval_v2` RCA | No graph + routing + inline_snapshot | **4/5**; 14186 formfeed; then 14371 empty / incomplete | `.../versions/___` |
| **Nov 3 midday** | `retrieval_v2` clean/restore | Scratch ban; later speed 8m/think256 | Clean 5/5 but resolve **2/5** then recovered toward **4/5** | `.../versions/___` |
| **Nov 3 ~12:00** | **`fast_v5` created** | New folder + `group4_kaggle_5task_dryrun_fast_v5` | Alias-hard gate + think 256; LB zip candidate | — (build day) |
| **Nov 3 PM** | `fast_v5` / v5a–f | Same gemma-notebook, prompt iterations | Often **3–4/5**; 14371 got 4 files then wrong semantics / incomplete; 14186 flaky | `.../versions/___` (several Saves) |
| **Nov 3 ~16:16** | `fast_v5` **v5g** | Prompt + `field_alias` schema fix; dry-run 9m | Notebook ready; **GPU quota blocked** before confirm run | pending next GPU |
| **Nov 4** | `fast_v5` / retrieval switch | Repo: one parameterized dry-run (`SUBMISSION=...`) | Team running when GPU allows; zip only if **14371 PASS** | `.../versions/___` |

---

## Fast agent summary (LB vs lab)

| Agent | LB score | One-line “what it did” |
|---|---|---|
| `fast_v1` | 0.12 | Short loop, think 512 |
| `fast_v2` | 0.08 | 15-call cap (too tight) |
| `fast_v3` | **0.13** | 5→**6 min** |
| `fast_v4` | **0.13** | No `write_file` + stronger prompt (tied v3) |
| `fast_v5` | TBD | 4-file alias + think 256 + 32 calls + **field_alias**; not uploaded yet |

---

## How to fill the version numbers
1. Kaggle → **gemma-notebook** → **Versions**
2. Sort by date (Nov 1 / Nov 3 / Nov 4)
3. For each Save that day, copy  
   `https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/<N>`
4. Paste into the table (or send the `N`s and we fill them)

Same base URL every time — only `<N>` changes.
