# Search Scope

Use this reference when deciding how deep to search.

## Fast Search

Search these first:

- `~/.codex/memories/MEMORY.md`
- `~/.codex/memories/memory_summary.md`
- `~/.codex/memories/rollout_summaries/`

This usually answers questions about preferences, prior decisions, reports, automations, and tool workarounds.

## Deep Search

Add `--sessions` only when the user needs exact command output or visible old conversation details:

```powershell
python <skill-dir>\scripts\search_codex_history.py "query words" --sessions --limit 50
```

Raw sessions can include noisy tool metadata. Summarize only user-visible content unless the user asks for debugging evidence.

## Automation Search

For recurring tasks, inspect `~/.codex/automations/*/automation.toml` and automation memory files before creating a new automation.

Prefer updating a matching automation over creating duplicates.
