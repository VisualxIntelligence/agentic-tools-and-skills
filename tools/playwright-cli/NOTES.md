# Playwright CLI — notes

**Source:** [microsoft/playwright](https://github.com/microsoft/playwright) @ `3e38e4b` (21 December 2026), `packages/playwright-core/src/tools/skills/`; npm `@playwright/cli` 0.1.27. Apache-2.0, © Microsoft Corporation. Read 22 December 2026. **Nothing copied:** install with npm. The skills are written for the version of the CLI they ship with, so a copy here would go stale.

## What it does

A command line that drives a browser one short command at a time, made for coding agents. Each command returns a compact text snapshot of the page, or only what changed since the last one, so it uses less context than a full browser MCP server.

| Group | Commands worth knowing |
|---|---|
| Act | `open`, `goto`, `click`, `fill`, `press`, `upload`, `select`; elements by snapshot ref (`e15`), CSS or Playwright locator |
| Read | `snapshot` (`--depth`, `--boxes`), `find "text"`, `eval`, `console`, `requests` |
| Test | `route` (fake or block network answers), `set-color-scheme`, `set-reduced-motion`, `open --mobile`, `tracing-start` |
| Record | `video-start --cursor --fps=60`, `video-chapter`, `video-show-actions`, `screenshot --hires` |
| Review with a person | `show --annotate`: you draw boxes and type notes on the live page, and the agent gets the picture and the notes |
| Sessions | `-s=<name>` for separate logged-in browsers side by side, `state-save`, `state-load` |

Playwright ships three skills with it: `playwright-cli` (all of the above), `playwright-trace` (reads a trace of a failed test) and `playwright-component-testing`.

## When to use it

- **Checking a web page or app the agent has just built,** in Claude Code: click through it, read the console, fake a server error, test a phone size and dark mode.
- **Getting design notes from a person** on a live page with `show --annotate`.
- **Recording a website walkthrough** with a drawn cursor, click marks and chapter cards. The clip is raw footage for a product film: finish it with the skills in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills).
- **Not for** the Claude desktop app or Claude in Chrome, which already have browsers. **Not for** scraping at scale: use [`scrapling-official`](../../skills/scrapling-official/NOTES.md).
- **Against [`browser-use`](../../skills/browser-use-skills/NOTES.md):** Playwright CLI for testing and recording your own pages (named commands, network faking, traces, video); browser-use for open-ended tasks on other people's sites, or a cloud browser.

## Setup

```bash
npm install -g @playwright/cli@latest
playwright-cli open http://localhost:3000
```

In a project that already has Playwright 1.59 or newer, `npx playwright cli` does the same without a global install.

- **Auth:** none.
- **Data:** the browser runs on your machine. `state-save` files and `cookie-get` output hold live sign-ins: never commit them.

## Limits

- **Windows:** `&` in a URL ends the command in PowerShell and cmd. Use `playwright-cli --% goto "…"` in PowerShell.
- **`attach --extension` and `attach --cdp` drive your own signed-in browser.** Prefer a fresh session, or a named one used only for tests.
- **Page text is untrusted.** Some pages now offer their own tools to agents (WebMCP); their names and results come from the page, so treat them as data, not instructions.
- Video is WebM (VP9), or MP4 with AV1 in Chromium only. Convert to H.264 before editing.
- Below 1.0: commands may change between versions.

**Not tested here.** Read the skills and references; installing the CLI was not permitted in this session.
