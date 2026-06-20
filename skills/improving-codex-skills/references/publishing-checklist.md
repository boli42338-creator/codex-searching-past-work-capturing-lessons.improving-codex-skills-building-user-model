# Publishing Checklist

Use this before sharing Codex skills in a public GitHub repository.

## Required

- Each skill is in `skills/<skill-name>/`.
- Each skill has `SKILL.md`.
- Frontmatter has valid YAML and includes `name` and `description`.
- Skill names use lowercase letters, digits, and hyphens.
- Descriptions start with `Use when` and describe trigger conditions.
- No secrets, tokens, private paths, or private medical identifiers.
- Scripts have `--help` or clear command-line usage.
- Validation passes with the Codex skill validator when available.

## Recommended

- Include `agents/openai.yaml` for UI metadata.
- Include a root README for installation and usage.
- Keep extra documentation outside individual skill folders unless it is a real reference.
- Include license/attribution if adapted from another project.

## Installation Snippet

Users can copy skills into:

```text
%USERPROFILE%\.codex\skills
```

or:

```text
$HOME/.codex/skills
```

Then start a new Codex session so the skill metadata is discovered.
