# Adding to the repo

How a skill, agent, tool, plugin, starter or prompt gets into this collection. The rules are the same as in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills), so anything that moves between the two repos needs no rework.

## 1. Pick the folder

| It is… | Goes in | Shape |
|---|---|---|
| A folder with a `SKILL.md` that teaches an agent one job | `skills/<name>/` | `SKILL.md`, optional `references/`, `scripts/`, `assets/`, `evals/` |
| A pack of several related skills from one source | `skills/<pack-name>/` | One subfolder per skill, one `NOTES.md` for the pack |
| A subagent definition (`<name>.md` with `name`, `description`, `tools`) | `agents/<name>/` | `<name>.md` plus `NOTES.md` |
| An MCP server, CLI or script the agent calls | `tools/<name>/` | The code, or only `NOTES.md` when it installs from npm, pip or a release |
| A Claude Code plugin (`.claude-plugin/plugin.json`) or marketplace | `plugins/<name>/` | The plugin as published, or only `NOTES.md` with the install command |
| An app, harness or project template to build on | `starters/<name>/` | The template |
| A system prompt, brief or reusable prompt | `prompts/<group>/` | Markdown files and a `README.md` |
| A guide, method or research write-up | `docs/guides/<name>/` or `docs/research/<name>/` | Markdown files and a `NOTES.md` |

Folder names are lowercase kebab-case (`pdf-redliner`, not `PDF_Redliner`). A skill's folder name should match the `name:` in its `SKILL.md`.

## 2. Check the licence before copying anything

- **MIT, Apache-2.0, BSD, ISC, MPL, CC0, Unlicense, CC BY:** copy it, keep its `LICENSE` file in the folder, and note any `NOTICE` file (Apache-2.0 requires it to travel with the code).
- **No licence file:** do not copy. GitHub's default is "all rights reserved". Add an entry to [`docs/reference-only.md`](docs/reference-only.md) saying what it is and where it lives, and re-implement the idea in your own words if you need it.
- **Non-commercial, source-available or "no competing products" licences** (CC BY-NC, BUSL, FSL, Elastic, Commons Clause): copy only with a bold warning at the top of `NOTES.md`, or write a link-only `NOTES.md`. Anything here may end up in client or paid work.
- **Third-party content inside a licensed repo** (brand logos, other people's prompts, sample data): leave it out and list it in `reference-only.md`.

## 3. Write the `NOTES.md`

Every item folder has one. Start from a template in [`docs/templates/`](docs/templates/README.md):

- [`NOTES-copied.md`](docs/templates/NOTES-copied.md): material copied from another repo.
- [`NOTES-link-only.md`](docs/templates/NOTES-link-only.md): nothing copied; it installs from a package manager or a release.
- [`NOTES-own.md`](docs/templates/NOTES-own.md): our own skill, agent or tool.

Every `NOTES.md` answers, in this order: **source** (repo, commit, date, licence), **what it does**, **when to use it** (and when not), **requirements** (runtimes, keys, paid services, OS), **using it** (the install line and one real example), **tested here** (what was actually run, and what wasn't), **changes from upstream**.

Write plainly. Say what it does, not how good it is. "Not tested here" is a fine thing to write; an untested claim of "works" is not.

## 4. Register it

In the same commit:

1. Add a row to the category `README.md` (for example [`skills/README.md`](skills/README.md)).
2. Add a row to the matching section of the root [`README.md`](README.md).
3. Add a row to [`SOURCES.md`](SOURCES.md) (copied or reviewed material) and, for a new survey, a line in "How the collection grew".
4. If it overlaps with a skill already here, update [`docs/choosing-a-skill.md`](docs/choosing-a-skill.md): which is the default for the job, and when to use the other.
5. If it is copied, add it to the licence table in the root README.

## 5. Run the check

```bash
python scripts/check_repo.py
```

It fails on: an item folder without `NOTES.md`; a `SKILL.md` or subagent file with a missing or malformed `name` / `description`; a copied folder without a `LICENSE`; a broken relative link in any Markdown file; anything that looks like an API key or token. Fix what it reports, then commit. The same check runs on every push and pull request (`.github/workflows/check.yml`).

## 6. Commit

One item (or one survey) per commit, with a message that names it: `Add skills/pdf-redliner (MIT, from acme/pdf-tools@1a2b3c4)`.

## Secrets

Agent tools need keys. None of them belong in git.

- Read keys from the environment (`process.env.X`, `os.environ["X"]`). Name the variables in `NOTES.md` under Requirements.
- Commit an `.env.example` with the variable names and empty values.
- MCP configs: commit `mcp.example.json` with `"${ENV_VAR}"` placeholders, never a filled-in `.mcp.json`.
- If a key is ever committed, rotate it at the provider first; removing it from history comes second.
