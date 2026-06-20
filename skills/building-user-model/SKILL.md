---
name: building-user-model
description: Use when the user expresses durable preferences, recurring working style, identity-relevant context, communication preferences, artifact preferences, or asks Codex to remember how they like work handled across sessions.
---

# Building User Model

## Overview

Maintain an evidence-based working model of the user. This is not mind reading or psychological profiling; it is a practical map of preferences, constraints, and recurring workflows that helps Codex collaborate better.

## Model Boundaries

Store:

- explicit preferences and instructions,
- repeated artifact choices,
- language and tone preferences,
- recurring professional domains,
- local machine/workspace conventions,
- source-quality expectations,
- approval and safety preferences.

Do not store:

- unsupported personality claims,
- sensitive personal data that is not needed for future work,
- secrets or credentials,
- medical/private identifiers,
- assumptions from a single ambiguous interaction.

## Evidence Levels

| Level | Meaning | Action |
| --- | --- | --- |
| Explicit | User directly asks or states a preference | Save as durable preference |
| Repeated | Seen across several tasks | Save with scope and examples |
| Inferred | Reasonable but not stated | Use only in current task; do not save |
| Stale | Old note may have changed | Re-check before relying on it |

## Workflow

1. State the user-model update plan before running commands.
2. Search existing memory first to avoid duplicates.
3. Classify the new fact by evidence level.
4. Save only scoped, useful, non-sensitive preferences.
5. Include source evidence: date, task group, file path, or rollout id.
6. If the preference conflicts with existing memory, preserve both only when contexts differ; otherwise propose an update.

## Useful User-Model Fields

Use `references/user-model-template.md` when drafting:

- communication style,
- command/tool approval preferences,
- artifact delivery preferences,
- recurring domains,
- local environment facts,
- verification expectations,
- privacy and safety boundaries.

## Common Mistakes

| Mistake | Fix |
| --- | --- |
| Inferring too much | Save only explicit or repeated evidence. |
| Treating preferences as universal | Scope by task type or workspace. |
| Forgetting drift | Add "re-check" for paths, tools, and automations. |
| Saving secrets | Never save credentials or tokens. |
