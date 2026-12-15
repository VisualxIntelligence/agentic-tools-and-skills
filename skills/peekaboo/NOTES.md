# Peekaboo — notes

**Source:** [openclaw/Peekaboo](https://github.com/openclaw/Peekaboo) @ `6708073` (13 December 2026), version 4.9.12. MIT, © 2025 Peter Steinberger ([LICENSE](LICENSE)). Copied 15 December 2026. **Copied:** the user-facing skill `skills/peekaboo/SKILL.md`, unchanged. **Not copied:** the app, the CLI and the MCP launcher, which install from Homebrew, npm or a signed release.

## What it does

Lets an agent see and drive a Mac: screenshots, a structured map of an app's interface from the Accessibility tree (with element IDs), then click, type, scroll, press keys, use menus and dialogs, all pinned to an exact window. Most input is delivered in the background, so the app does not have to come to the front. The skill teaches that observe → pick an element → act loop, the permission set-up and when to fall back to it from another computer-use tool.

- **The same tools as an MCP server:** `peekaboo mcp` over stdio (`image`, `see`, `click`, `scroll`, `type`, `press`, `set_value`, `select_text`, `action`, menus, windows, dialogs). Every action tool changes something on screen; treat them as writes.

## When to use it

- Automating native macOS apps that have no API or connector, and checking a Mac app's UI during development.
- **Not on Windows or Linux.** It needs macOS 15 or later. On the Windows workstation, use the Claude desktop app's computer use instead.
- **Not for websites:** a browser tool is faster and more reliable there.

## Requirements

- macOS 15+, Screen Recording permission (capture) and Accessibility permission (inspect and act); the permissions guide upstream covers both.
- CLI: `brew install openclaw/tap/peekaboo`. MCP package: Node.js 22+.

## Using it

```bash
ln -s "$PWD/skills/peekaboo" ~/.claude/skills/peekaboo
claude mcp add peekaboo -- npx -y @steipete/peekaboo mcp     # optional: the MCP tools
peekaboo permissions status
```

**Not tested here.** The sandbox is Linux; nothing was installed or run.

## Changes from upstream

- **Copied unchanged.** `SKILL.md`. Its links point to the upstream docs.
- OpenClaw's own bundled `peekaboo` skill (in [`openclaw-skills`](../openclaw-skills/NOTES.md)'s source) is an older, shorter copy and was not taken.
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
