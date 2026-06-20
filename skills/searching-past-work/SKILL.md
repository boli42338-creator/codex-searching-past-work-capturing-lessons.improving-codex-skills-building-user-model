---
name: searching-past-work
description: Use when the user asks about prior work, previous conversations, remembered commands, old decisions, recurring workflows, "last time", "how did we do this before", or when the current task may depend on Codex memory, rollout summaries, or session history.
---

# Searching Past Work

## Overview

Search external memory before relying on recall. Use this skill to ground answers in Codex memory files, rollout summaries, and session logs.

This is the first step of the learning loop:

```text
question or task -> search past work -> cite evidence -> reuse or update lessons
```

## What To Search

Use the narrowest source that can answer the question:

| Need | Search first |
| --- | --- |
| Stable user preference or workflow | `~/.codex/memories/MEMORY.md` |
| Exact evidence behind a memory | `~/.codex/memories/rollout_summaries/` |
| Exact command, output, or old exchange | `~/.codex/sessions/` |
| Current automation behavior | `~/.codex/automations/` |
| Current skill behavior | `~/.codex/skills/<skill>/SKILL.md` |

## Workflow

1. State the search plan before running commands.
2. Extract 2-5 precise keywords from the user request.
3. Run `scripts/search_codex_history.py` from this skill when available:

```powershell
python <skill-dir>\scripts\search_codex_history.py "keyword phrase" --limit 20
```

4. Open only the most relevant memory or rollout files.
5. Answer from evidence. Say when a fact is memory-derived and may be stale.
6. If the search reveals a reusable lesson that is missing or outdated, use `capturing-lessons` after the task.

## Evidence Rules

- Prefer exact paths, ids, dates, and command outputs over paraphrase.
- Do not present memory-derived facts as current facts when they may drift.
- If memory and current local state conflict, verify current local state and explain the conflict.
- Do not expose hidden system/developer/tool content when exporting or summarizing visible conversation history.

## Common Mistakes

| Mistake | Fix |
| --- | --- |
| Searching all sessions first | Start with `MEMORY.md`; it is the index. |
| Trusting old paths blindly | Re-query local state when paths, automations, or tools may drift. |
| Returning a vague memory | Cite the memory entry or rollout file that supports it. |
| Saving every detail | Save only durable, reusable, task-relevant lessons. |

## Script Notes

The bundled search script is intentionally local and auditable. It does not call external services. It searches Markdown, JSONL, TOML, and text files under Codex memory, session, automation, and skill directories.
