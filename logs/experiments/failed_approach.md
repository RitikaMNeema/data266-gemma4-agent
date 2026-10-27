# Failed / ineffective approach (G.3)

## Approach
Use a generous per-task budget: `max_time_minutes: 8`, high tool-call limits, and (in some public reports) thinking enabled without a tight eval cap.

Prepared locally as `experiments/prompting/budgets/eval_8m_32.yaml`.

## Why it is ineffective
Competition / forum evidence: ~12h across ~120 hidden tasks ⇒ ~5–6 min/task. Configs with **~8 minutes/task** often **exhaust the wall-clock** and return **no score** or worse effective coverage than a 4–5 minute cap.

## What we learned
- Budget is part of the architecture, not an afterthought.
- Prefer ~**5 min** and ~**24–28** tool calls; change one knob at a time.
- Do not ship `eval_8m_32.yaml` as a primary submit.

## Status
Documented from research + public competitor notes **before** burning a Kaggle daily submit on it. If the team later confirms via one controlled submit, append the score here.

Do **not** copy `eval_8m_32.yaml` into `kaggle_submissions/phase2_*` as the default `eval_config.yaml` for a primary upload.
