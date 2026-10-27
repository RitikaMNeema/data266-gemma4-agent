# Error analysis template (fill during Phase 3)

Taxonomy for failed public tasks / traces:

| Category | Meaning | Mitigation |
|---|---|---|
| Localization | Wrong file/symbol | Graph tools + analyzer |
| Bad edit | Wrong patch / API break | Smaller edits; exact old_string |
| Verify fail | Targeted test still red | Better reproduce step |
| Timeout / budget | Hit eval_config or 12h | Tighter budgets; submit earlier |
| Context truncation | Tool output clipped | `tail` / short reads |

*Phase 2 local prep: structure ready; populate with real traces after runs.*
