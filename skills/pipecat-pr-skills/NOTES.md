# Pipecat PR skills — notes

**Source:** [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) @ `86d7841` (12 December 2026), three of the twelve skills in `.claude/skills/`. BSD-2-Clause, © 2024–2026 Daily ([LICENSE](LICENSE)). Copied 13 December 2026. A pack of three; install the ones you want.

## What it does

Three skills from Pipecat's contributor workflow that work in any git repo:

| Skill | Does |
|---|---|
| [`squash-commits/`](squash-commits/SKILL.md) | Regroups a messy branch into a few logical commits without changing any file content: checks for uncommitted work, makes a backup branch, soft-resets to `main`, proposes groups and asks before committing |
| [`prose-review/`](prose-review/SKILL.md) | Checks that added comments, docstrings and changelog lines describe the code as it is, not the story of the change ("previously…", "now we…", "tested and works"); reviews added lines only, with calibrated examples of what to keep |
| [`pr-description/`](pr-description/SKILL.md) | Writes or updates a GitHub PR description for a reviewer who hasn't seen the issue: why the change exists first, then 3–6 labelled bullets by behaviour, Breaking Changes and Fixes only when they apply |

## When to use it

- Cleaning up a branch before review (`/squash-commits`), checking your comments read well later (`/prose-review branch`), and writing the PR (`/pr-description 123`).
- Pairs with this repo's [`security-audit`](../security-audit/NOTES.md) diff review on the same PR.
- **Not** an automated reviewer of code correctness.

## Requirements

- git; the GitHub CLI (`gh`) signed in, for `pr-description`.
- `squash-commits` and `prose-review` diff against a branch named `main`; edit the commands if your default branch is different.
- `prose-review` treats a "Writing for Future Readers" section in `AGENTS.md` as the authority when there is one; without it the skill's own test applies.

## Using it

```bash
ln -s "$PWD/skills/pipecat-pr-skills/prose-review" ~/.claude/skills/prose-review
```

**Not tested here.** Files copied and read; nothing run.

## Changes from upstream

- **Copied.** `squash-commits`, `prose-review` and `pr-description`, unchanged. `pr-description` keeps its worked example about Pipecat's own text handling.
- **Left out.**
  - `code-review`: it reads as adapted from Anthropic's code-review plugin for Claude Code, and Anthropic's Claude Code repo is not open-licensed ("All rights reserved"). Left out to be safe.
  - `pr-submit` and `changelog`: they depend on Pipecat's `changelog/` folder convention.
  - `cleanup`, `docstring`, `update-docs`, `update-rtvi`, `provider-research`, `provider-research-digest`: these are tied to Pipecat's own code and docs.
- **Changed.** `squash-commits/SKILL.md`: the `description` is now in double quotes. Upstream's unquoted text contains "Safe: creates", and that colon makes the frontmatter invalid YAML, so strict skill loaders can reject the skill. The wording is unchanged.
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
