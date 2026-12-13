# browser-use skills — notes

**Source:** [browser-use/browser-use](https://github.com/browser-use/browser-use) @ `b9e1469` (11 December 2026), the `skills/` folder. MIT, © 2024 Gregor Zunic ([LICENSE](LICENSE)). Copied 13 December 2026. A pack of five skills; install only the ones you need.

## What it does

Skills for driving a real browser through **browser-use**, a Python library and CLI that controls Chrome over the DevTools Protocol, locally or in Browser Use Cloud.

| Skill | Does | Runs on |
|---|---|---|
| [`browser-use/`](browser-use/SKILL.md) | Direct browser control: the agent writes short Python against pre-imported helpers (`new_tab`, `page_info`, `click_at_xy`, `js`, `cdp`…) piped into `browser-use`. Its own tabs only, never yours; screenshots as proof after changing anything | Your local Chrome, or a cloud browser |
| [`open-source/`](open-source/SKILL.md) | Reference for writing code against the browser-use 1.0 library (`Agent`, `Browser`, `Tools`, models, sensitive data, migrating from 0.x) | Your code |
| [`qa/`](qa/SKILL.md) | QA-tests a site or local dev server and returns a 1–5 score with evidence; fans out to subagents for many flows | **Browser Use Cloud** (required) |
| [`cloud/`](cloud/SKILL.md) | Reference for the Browser Use Cloud REST API (v2–v4) and SDKs | Browser Use Cloud |
| [`remote-browser/`](remote-browser/SKILL.md) | An isolated cloud browser for an agent on a machine with no usable Chrome | Browser Use Cloud |

The library also serves an MCP server (`browser-use --mcp`, one `browser_exec` tool that runs the same Python).

## When to use it

- An agent needs a browser and you work in Claude Code or another harness without one: automation, scraping JavaScript pages, testing your own app.
- QA on a web app before release (`qa`).
- **Not for** reading public pages: the skill itself says to use a plain fetch first. **Not for** the Claude desktop app or Claude in Chrome sessions, which already have browsers. For heavy scraping, compare [`scrapling-official`](../scrapling-official/NOTES.md).

## Requirements

- The CLI: `uv tool install browser-use` (version 1.x), then `browser-use --doctor`.
- Local mode drives your installed Chrome, with your sign-ins. Treat that like any agent acting in your own browser.
- **Cloud mode bills.** `qa`, `cloud` and `remote-browser` need a Browser Use Cloud account (`browser-use auth login`); remote browsers bill until they stop or time out.
- Generic names: `qa`, `cloud` and `open-source` may clash with other skills of the same name in `~/.claude/skills/`. Rename the folder and its `name:` if they do.

## Using it

```bash
ln -s "$PWD/skills/browser-use-skills/browser-use" ~/.claude/skills/browser-use
```

Then, for example: "Open our staging site, sign up with a test email and tell me where the flow breaks", or `/qa localhost:5173 the checkout`.

**Not tested here.** Files copied and read; the CLI was not installed and nothing was run.

## Changes from upstream

- **Copied.** `skills/browser-use`, `skills/open-source`, `skills/qa`, `skills/cloud`, `skills/remote-browser`. Unchanged.
- **Left out.** `skills/x402`: it sets up a crypto wallet (USDC on Base) so an agent can pay for cloud tasks itself. An agent spending money from a wallet needs a deliberate decision, not a default install. Also left out: `browser_use/skills/browser-use/SKILL.md`, the copy bundled inside the Python package.
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
