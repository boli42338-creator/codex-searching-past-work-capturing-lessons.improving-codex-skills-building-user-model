---
name: improving-codex-skills
description: Use when repeated task experience suggests creating, revising, validating, or publishing Codex skills; when a workflow should become reusable procedural knowledge; or when a skill failed, triggered poorly, missed context, or needs safer instructions.
---

# Improving Codex Skills

## Overview

Promote repeated experience into reusable Codex skills. Treat skill changes like code changes: evidence first, narrow scope, validation before claiming success.

Use this skill after `searching-past-work` and `capturing-lessons` reveal a repeated pattern.

## Decision Rule

Create or update a skill when:

- the workflow is reusable across projects or sessions,
- the correct behavior is not obvious from general knowledge,
- repeated failures show a procedural gap,
- scripts or references would save future context,
- or the user asks to create/install/share a skill.

Use memory instead when:

- the lesson is mostly a user preference,
- it is project-specific,
- it is a path/id/name that may drift,
- or it is not enough to justify a new workflow.

## Workflow

1. State the skill-improvement plan before running commands.
2. Search past work for evidence of repeated need.
3. Pick one skill boundary. Do not bundle unrelated workflows.
4. Draft or patch `SKILL.md` with:
   - concise trigger-focused frontmatter,
   - a short overview,
   - a concrete workflow,
   - common mistakes,
   - references or scripts only when useful.
5. Validate structure with the available quick validator.
6. Run a practical smoke test when the skill includes scripts.
7. For user-facing distribution, place the skill under a GitHub-ready `skills/<skill-name>/` folder.
8. Do not overwrite existing installed skills without checking for local user edits.

## Trigger Frontmatter Rules

- `name` uses lowercase letters, digits, and hyphens.
- `description` starts with `Use when`.
- Describe triggering situations, not the full workflow.
- Keep the description specific enough for discovery.

## Safety Rules

- Never store secrets in skills.
- Do not add hidden policy claims or fake official status.
- Keep personal-machine paths in examples only when the skill is explicitly local.
- If a skill writes memory or files outside the workspace, require explicit user intent or approval.

## Publishing Checklist

Use `references/publishing-checklist.md` before sharing:

- `SKILL.md` exists and validates.
- Optional `agents/openai.yaml` matches the skill.
- Scripts run locally and have `--help`.
- README or package docs explain installation without extra clutter inside each skill.
- License and attribution are clear if borrowed from another project.

## Common Mistakes

| Mistake | Fix |
| --- | --- |
| Turning every task into a skill | Use memory for one-off lessons. |
| Writing a long manifesto | Put only operational guidance in `SKILL.md`. |
| Copying Hermes commands directly | Rewrite for Codex tools and filesystem layout. |
| Editing installed skills blindly | Check current content and preserve user changes. |
