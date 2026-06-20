---
name: capturing-lessons
description: Use when a task finishes, a bug or workflow was resolved, the user gives a durable preference, a command sequence worked, an automation/report pattern was established, or repeated friction should become Codex memory rather than staying only in chat.
---

# Capturing Lessons

## Overview

Turn completed work into durable external memory. Capture only lessons that are likely to help future Codex sessions.

Memory is not model training. It is an auditable retrieval layer:

```text
completed task -> durable lesson -> searchable memory -> future reuse
```

## Save Or Skip

Save:

- Explicit user preferences, especially phrased as "remember", "以后", "always", or "next time".
- Stable workflow patterns: commands, APIs, paths, artifact formats, verification steps.
- Failure modes and fixes that are likely to recur.
- Automation ids, report paths, naming patterns, and schedule decisions.
- Source policies for high-stakes work, such as medical, legal, or financial evidence requirements.

Skip:

- One-off task details with no future value.
- Secrets, API keys, tokens, credentials, private medical identifiers, or unnecessary personal data.
- Speculation about the user.
- Facts that need frequent re-verification unless the memory says to re-check.

## Workflow

1. State the capture plan before running commands.
2. Re-read the final state of the task and any verification evidence.
3. Decide whether the lesson belongs in user profile preference, task/workflow memory, automation memory, or a future skill update.
4. Draft a small memory update note when direct memory edits are not allowed.
5. Include evidence: source file, rollout id, automation id, command, or date.
6. Keep the entry scoped. Write when it applies and when it does not.

## Recommended Entry Shape

Use `references/memory-note-template.md` for ad hoc memory notes.

For task memories, include:

- task group,
- scope,
- applies_to,
- rollout summary or evidence path,
- keywords,
- user preferences,
- reusable learnings,
- failure modes and fixes.

## Quality Bar

A good memory should answer:

- Will this help in a future session?
- Is the scope clear enough to avoid misuse?
- Is there evidence?
- Would the user be comfortable seeing this saved?
- Does it avoid secrets and unsupported personality claims?

## Common Mistakes

| Mistake | Fix |
| --- | --- |
| Saving a transcript | Save the reusable lesson, not the conversation. |
| Overgeneralizing from one task | Add `applies_to` and re-check instructions. |
| Saving sensitive data | Store paths and public ids only when needed; never store secrets. |
| Updating memory silently after a preference request | State what is being remembered and where. |
