# Templates

Copy the one you need into the item's folder, rename it, and replace every `<…>` placeholder. `scripts/check_repo.py` skips this folder, so placeholders here do not fail the check.

| Template | Copy to | Use for |
|---|---|---|
| [`NOTES-copied.md`](NOTES-copied.md) | `<category>/<name>/NOTES.md` | Material copied from another repo |
| [`NOTES-link-only.md`](NOTES-link-only.md) | `<category>/<name>/NOTES.md` | Nothing copied: it installs from npm, pip, a release or a plugin marketplace |
| [`NOTES-own.md`](NOTES-own.md) | `<category>/<name>/NOTES.md` | Our own skill, agent or tool |
| [`SKILL.md`](SKILL.md) | `skills/<name>/SKILL.md` | A new skill of our own |
| [`agent.md`](agent.md) | `agents/<name>/<name>.md` | A new subagent of our own |
| [`trigger-evals.json`](trigger-evals.json) | `skills/<name>/evals/trigger-evals.json` | Should-trigger and should-not-trigger prompts |
| [`SOURCES-row.md`](SOURCES-row.md) | a row in `SOURCES.md` | Recording where something came from |
