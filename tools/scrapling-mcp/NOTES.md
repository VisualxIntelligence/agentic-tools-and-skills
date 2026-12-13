# Scrapling MCP server — notes

**Source:** [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) @ `d36a41d` (8 December 2026), version 0.5.3. BSD-3-Clause, © 2024 Karim Shoair. Read 13 December 2026. **Nothing copied:** install with pip or Docker; the server ships inside the `scrapling` package. Listed in the MCP registry as `io.github.D4Vinci/Scrapling`.

## What it does

Gives an agent web scraping and a stealth browser as MCP tools, so it can fetch pages that its own web fetch cannot (JavaScript, bot checks, logins it is given), act on them and read the result as Markdown, HTML, text or screenshots.

**17 tools** (listed from the running server here):

| Group | Tools | Writes or changes anything? |
|---|---|---|
| One-shot fetch | `make_request` (HTTP with browser fingerprint), `browser_fetch_once` (stealth browser, Cloudflare bypass) | Sends requests to the target site |
| Sessions | `open_request_session`, `browser_open`, `close_session`, `list_sessions` | No |
| Fetch in a session | `session_make_request`, `browser_fetch` | Sends requests to the target site |
| Read the open page | `browser_extract`, `browser_screenshot`, `browser_observe`, `browser_network_requests`, `browser_network_request` | No |
| Act on the page | `browser_actions` (click, type, fill forms, drag, keys, dialogs), `browser_evaluate` (run JavaScript) | **Yes**: can submit forms and change things on the site |
| Login state | `browser_save_state`, `browser_load_state` | Writes cookie/storage JSON files under `SCRAPLING_STATE_DIR` (default `.scrapling_sessions/`) |

- **Prompt-injection cleaning** is on by default (`main_content_only=true`): hidden elements, `aria-hidden`, comments, `<template>` and zero-width characters are stripped before the agent sees the text.
- Ads and ~3,500 tracker domains are blocked in browser tools, which saves tokens.
- Requests to private and internal IP addresses are always refused by the MCP server.

## When to use it

- When the agent needs to browse and scrape interactively: open a page, look, click, read the network calls behind the data.
- For one-off fetches where writing Python would be overkill.
- Pair it with the [`scrapling-official`](../../skills/scrapling-official/NOTES.md) skill: the skill carries the MCP guide in `references/mcp-server.md` and the rules for choosing a fetcher.
- Same legal cautions as the skill: read them there before scraping a site that blocks bots.

## Setup

```bash
python -m venv ~/.venvs/scrapling && ~/.venvs/scrapling/bin/pip install "scrapling[ai]>=0.5.3"
~/.venvs/scrapling/bin/scrapling install --force        # browsers, for the browser_* tools
claude mcp add scrapling -- ~/.venvs/scrapling/bin/scrapling-mcp
```

On Windows, point at `...\Scripts\scrapling-mcp.exe` in the venv.

Docker: `docker run -i --rm pyd4vinci/scrapling mcp` as the command.

- **Transport:** stdio by default (only the program that started it can reach it). `scrapling-mcp --http` switches to Streamable HTTP and **refuses to start without a token**: `--auth-token "$(openssl rand -hex 32)"` or `SCRAPLING_MCP_AUTH_TOKEN`. Never run `--http --no-auth` on a reachable port: anyone who can reach it can make the machine fetch any URL.
- **Auth:** none for the server in stdio mode. Proxy credentials and CDP URLs are optional arguments the user supplies.
- **Data:** pages are fetched from the machine running the server; nothing goes to Scrapling's authors. State files hold session cookies: treat them as secrets and keep `.scrapling_sessions/` out of git.

## Limits

- Browser tools need the browser download (several hundred MB) and enough memory for Chromium.
- Network history keeps only completed requests and text bodies, within size limits.
- Bot-check bypass depends on the target's current protection and can stop working when it changes.

**Tested here 13 December 2026** (Linux, Python 3.13): installed `scrapling[ai]==0.5.3`; started `scrapling-mcp` over stdio; `initialize` returned server `Scrapling` 0.5.3 and `tools/list` returned the 17 tools above. No tool was called (browsers not installed).
