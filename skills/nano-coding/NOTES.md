# nano-coding — notes

**Source:** [NVlabs/nanolize](https://github.com/NVlabs/nanolize) @ `b184db3` (21 December 2026), the `nano-skill/nano-coding/` folder. Apache-2.0, © 2026 NVIDIA CORPORATION & AFFILIATES ([LICENSE](LICENSE)). Copied 23 December 2026.

## What it does

One page of rules that makes an agent write **less code the first time**, and stop when the job is done.

- **Before writing:** find what the change touches, build only what was asked, make one pass and one check.
- **Reuse first:** what the repo already has, then the standard library, then an installed package, then new code.
- **Flat structure:** one to three files for a new project; no wrapper, class or factory until a second caller needs it.
- **What it protects:** types, licence headers, public help text, checks on untrusted input, and safe file replacement.

## When to use it

- **Small tools and scripts**: converters, checkers, render helpers, one-page apps. This is where agents over-build most.
- **Not for a codebase with its own conventions that you share with a team.** It tells the agent to respect them on edits, but its taste is terse.
- **Conflicts:** its description says "always-on", so it will load for most coding work. Don't keep it beside `tdd-workflow` or `coding-standards` (both on this account): they ask for more tests, comments and layers than this one allows. Install it per project.
- **For films made in code**, use its sister `nano-code2video` in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills/tree/main/skills/nano-code2video) instead. It bans more, including READMEs.
- **To shrink a repo that already exists**, see the [`nanolize`](../../plugins/nanolize/NOTES.md) plugin.

## Requirements

None. It is a single `SKILL.md` with no scripts.

## Using it

```bash
cp -R skills/nano-coding <project>/.claude/skills/nano-coding
```

Then ask for the work as usual: *"Write a script that renames these exports by date."*

**Not tested here.** Read in full. NVIDIA publishes measured savings for the video skill and for nanolize, but none for this skill on its own.

## Changes from upstream

- **Copied.** `SKILL.md` unchanged, with the repo's `LICENSE`.
- **Added.** This `NOTES.md`.
