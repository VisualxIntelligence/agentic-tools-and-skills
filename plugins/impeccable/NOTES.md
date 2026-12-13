# Impeccable — notes

**Source:** [pbakaus/impeccable](https://github.com/pbakaus/impeccable) @ `6a5c946` (12 December 2026). Apache-2.0 (the repo's `LICENSE`; third-party notices in its `NOTICE.md`). Read 13 December 2026. **Nothing copied:** install from its marketplace.

## What it adds

A design vocabulary and review loop for coding agents building UI, aimed at interfaces that look generic or AI-made.

- **Skill `impeccable`** with commands such as `adapt`, `animate`, `audit`, `bolder`, `clarify`, `colorize`, `critique` and `craft` (each a reference file), including native Android and iOS variants.
- **Five subagents:** asset producer, documenter, finish reviewer, manual-edit applier, motion reviewer.
- **Hooks (they run without asking):** a `SessionStart` hook, a `PostToolUse` hook on every `Edit`/`Write` that scans changed UI files and hands findings back to the agent (5 s timeout), and a `Stop` hook that runs a deeper design pass (30 s timeout). All three run the plugin's own `scripts/impeccable` binary.
- Works across many harnesses (Claude Code, Codex, Copilot, Cursor, Gemini CLI and others).

## When to use it

- Restyling or polishing a website or app UI with Claude Code: the vault this came from sells a "48-hour website makeover" with it.
- Design critique of a front end before launch.
- **Overlap:** this account already has `frontend-design`, `design-audit`, `ui-ux-pro-max` and the `design` plugin. Pick one design reviewer per project, or the hooks and skills will compete.

## Install

```text
/plugin marketplace add pbakaus/impeccable
```

Then open `/plugin` and install Impeccable.

## What to check

- The hooks fire on **every** edit and at the end of every turn in projects where the plugin is enabled. Disable it outside front-end projects.
- Read `skills/impeccable/scripts/` before trusting it: hooks run that code on your machine.

**Not tested here.** Tree, marketplace and hooks files read; nothing installed.
