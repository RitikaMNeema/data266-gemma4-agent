# Budget / sampling ablations

Copy a chosen yaml into a `kaggle_submissions/phase2_*/` folder as `eval_config.yaml`, then zip that folder for Kaggle. Change **one** knob per run. Next upload is `phase2_fast_v2/`, which uses 5 min / **15** tool calls (one knob vs the 0.12 baseline/fast_v1).

| Variant | max_time_minutes | max_tool_calls | Why |
|---|---|---|---|
| (default in phase2 folders) | 5 | 28 | Research sweet spot |
| `eval_5m_24.yaml` | 5 | 24 | Slightly tighter tools |
| `eval_4m_28.yaml` | 4 | 28 | More tasks fit in 12h |
| `eval_8m_32.yaml` | 8 | 32 | **Ineffective** — see `logs/experiments/failed_approach.md` |
