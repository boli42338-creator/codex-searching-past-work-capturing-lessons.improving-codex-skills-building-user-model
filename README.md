# Codex Learning Loop Skills

This package ports the useful parts of Hermes-style self-improvement into native Codex skills:

```text
past work search -> lesson capture -> skill improvement -> user model refinement
```

It does not modify model weights. It builds an auditable external learning loop using Codex skills, local memory files, rollout summaries, session search, and optional automations.

## Skills

- `searching-past-work`: search Codex memories, rollout summaries, sessions, skills, and automations before relying on recall.
- `capturing-lessons`: turn completed work into durable memory update notes.
- `improving-codex-skills`: create, revise, validate, and publish reusable Codex skills from repeated evidence.
- `building-user-model`: maintain a scoped, evidence-based user working model.

## Install

Copy the folders under `skills/` into your Codex skills directory.

Windows:

```powershell
Copy-Item -Recurse -Force .\skills\* "$env:USERPROFILE\.codex\skills\"
```

macOS/Linux:

```bash
cp -R skills/* "$HOME/.codex/skills/"
```

Start a new Codex session after installation so the skill metadata is discovered.

## Search Script

The search script lives in:

```text
skills/searching-past-work/scripts/search_codex_history.py
```

Example:

```powershell
python .\skills\searching-past-work\scripts\search_codex_history.py "urology automation" --limit 20
```

Add `--sessions` for deeper searches over raw session logs.

## Safety Model

- Memory is evidence-backed and scoped.
- User model entries require explicit or repeated evidence.
- Skill changes should be validated before publication.
- Secrets and credentials must never be saved in memory or skills.

## Suggested Automation

Run a weekly Codex review that searches recent memory and work summaries, proposes memory updates, and suggests skill improvements. Keep it review-oriented: the automation should propose changes rather than silently rewriting installed skills.
