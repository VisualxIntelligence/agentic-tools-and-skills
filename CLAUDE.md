# Working in this repo

This is a curated collection of agent skills, subagents, tools, plugins, starters and prompts. It is a library, not an app: most changes add or update one item folder and its documentation.

## Layout

- `skills/`, `agents/`, `tools/`, `plugins/`, `starters/`, `prompts/`: one folder per item, each with a `NOTES.md`.
- `docs/`: method (`techniques.md`), `choosing-a-skill.md`, `reference-only.md`, `guides/`, `research/`, `templates/`.
- `SOURCES.md`: provenance of every copied or reviewed repo.
- `scripts/check_repo.py`: run before every commit.

## When asked to add a skill, agent, tool or plugin

Follow `CONTRIBUTING.md` exactly. In short:

1. Read the upstream `LICENSE` first. No licence → do not copy; write a `docs/reference-only.md` entry instead.
2. Copy into the right folder with its `LICENSE` (and `NOTICE`). Record the upstream commit hash (`git ls-remote` or the clone's `HEAD`).
3. Write `NOTES.md` from the matching template in `docs/templates/`. Fill in "Tested here" with what you actually ran; write "Not tested here" when nothing was run.
4. Register the item: the category `README.md`, the root `README.md`, `SOURCES.md`, and `docs/choosing-a-skill.md` if it overlaps with an existing skill.
5. Run `python scripts/check_repo.py` and fix everything it reports.

## When asked to write a new skill of our own

- Start from `docs/templates/SKILL.md` and follow `docs/techniques.md`.
- The `description` is what makes the skill trigger: say what it does and when to use it, with the words a user would actually type.
- Put deterministic steps in `scripts/` and test them. Put long reference material in `references/` and point to it from `SKILL.md`.
- Add `evals/` with at least a few should-trigger and should-not-trigger prompts.

## Conventions

- British spelling (licence, colour, organisation), plain sentences, no marketing words.
- Folder names: lowercase kebab-case. A skill folder name matches its `name:` frontmatter.
- Never commit secrets, `.env` files, `.claude/settings.local.json` or filled-in MCP configs.
- Do not edit copied upstream files except where `NOTES.md` records the change under "Changes from upstream".
- Dates in docs are written "13 December 2026".
