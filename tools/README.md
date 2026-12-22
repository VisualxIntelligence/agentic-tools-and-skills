# Tools

MCP servers, CLIs and scripts that agents call. A folder holds either the tool's code (copied with its licence, or our own) or, when the tool installs from npm, pip or a release, only a `NOTES.md` with setup, permissions and limits.

Adding one? Use [`../docs/templates/NOTES-link-only.md`](../docs/templates/NOTES-link-only.md) for install-only tools.

## MCP servers

Servers that give an agent access to an app or service.

| Folder | What it does | Transport / install | Auth | Source |
|---|---|---|---|---|
| [`scrapling-mcp/`](scrapling-mcp/NOTES.md) | 17 tools for scraping and a stealth browser: one-shot and session fetches, page actions, JavaScript, screenshots, network history, saved login state; strips hidden prompt-injection text | stdio (or Streamable HTTP with a required token); `pip install "scrapling[ai]"` or Docker | None in stdio | D4Vinci/Scrapling (BSD-3-Clause) |
| [`firecrawl/`](firecrawl/NOTES.md) | Web pages → Markdown and data for agents: scrape, crawl, map, search; cloud, keyless tier or a local binary | `npx -y firecrawl-mcp`; CLI; `firecrawl-local` | `FIRECRAWL_API_KEY` (cloud) | firecrawl/firecrawl (AGPL-3.0) |
| [`activepieces/`](activepieces/NOTES.md) | Built-in MCP for building and testing automation flows across 280+ apps; pieces also usable as MCP tools | Streamable HTTP at `/mcp/platform` on your instance | OAuth | activepieces/activepieces (MIT core + commercial `ee`) |
| [`changedetection-io/`](changedetection-io/NOTES.md) | Built-in MCP for page-change monitoring: watches, diffs, history, screenshots, notifications; read and write tools split | Your instance; token per client | Token with per-area permissions | dgtlmoon/changedetection.io (Apache-2.0) |
| [`dify/`](dify/NOTES.md) | Dify's own MCP endpoint (`dify_find`, `dify_read`, `dify_write`, `dify_destructive`, `dify_skill`) and the difyctl CLI: run Dify workflow and chatflow apps, manage plugins, models and credentials; plus notes on self-hosting Dify | Streamable HTTP at `/openapi/v1/mcp`; difyctl from GitHub releases | Personal access token (`dpat_…`) | langgenius/dify (modified Apache-2.0) |
| [`mcp-reference-servers/`](mcp-reference-servers/NOTES.md) | The seven official reference servers: Filesystem, Git, Fetch, Memory, Sequential Thinking, Time, Everything; educational, not production | `npx` / `uvx`, stdio | None | modelcontextprotocol/servers (MIT → Apache-2.0) |
| [`treg/`](treg/NOTES.md) | Gateway to about 4,400 pay-per-call tools from 150+ providers (SEO, social, enrichment, ads, web data, reviews, media models); compares providers on price and success rate; spend caps; the team's own keys and OAuth connections served without exposing them; self-hostable | Remote MCP `https://treg.to/mcp/` (claude.ai connector `/mcp/v2/`), `treg` CLI, Claude Code plugin | treg token (`trg_live_…`); provider keys stay server-side | superdesigndev/treg (notes only) |
| [`freefall/`](freefall/NOTES.md) | A voice and screen agent (talk, it clicks) with any planner model, a fast decision model and a safety gate; its MCP server gives other agents the screen (`freefall_observe`) and hands (`freefall_act`, `freefall_point` click and type) in dry-run, background, drive or guide mode. Mac app; Windows and Linux terminal clients in preview | stdio `freefall mcp`, or HTTP on 127.0.0.1 with a token; app from GitHub releases | The planner's API key; `FREEFALL_MCP_TOKEN` for HTTP | walidboulanouar/freefall (MIT; notes only) |

## CLIs and scripts

Command-line tools and scripts an agent runs from the shell.

| Folder | What it does | Stack | Source |
|---|---|---|---|
| [`mcporter/`](mcporter/NOTES.md) | Call any MCP server from the shell or TypeScript, reusing Claude Code's and other clients' configs; generate a CLI or typed client; record and replay sessions | Node 24+, npm | openclaw/mcporter (MIT) |
| [`playwright-cli/`](playwright-cli/NOTES.md) | Drive and test a browser in short commands: click through your own pages, fake network answers, collect a person's notes on the live page, record walkthrough videos with a cursor and chapters | npm `@playwright/cli` | microsoft/playwright (Apache-2.0; notes only) |

## Evals and testing

Running prompt and skill evals, comparing models, checking outputs.

| Folder | What it does | Stack | Source |
|---|---|---|---|
| *(none yet)* | | | |

## Memory and context

Retrieval, long-term memory, context compaction and documentation lookup for agents.

| Folder | What it does | Stack | Source |
|---|---|---|---|
| *(none yet)* | | | |

## What every MCP server's `NOTES.md` records

- **Install and config:** the exact command (`claude mcp add …`) or a `mcp.example.json` with `${ENV_VAR}` placeholders. Never a filled-in config.
- **Tools it exposes** and which of them write, send, delete or spend money.
- **Auth:** which key or OAuth scope, and the narrowest one that works.
- **Data:** what leaves the machine, any telemetry and how to turn it off.
- **Tested here:** which tools were actually called, on which OS.
