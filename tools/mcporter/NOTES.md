# MCPorter — notes

**Source:** [openclaw/mcporter](https://github.com/openclaw/mcporter) @ `8d15349` (14 December 2026), version 0.18.0. MIT, © 2026 Peter Steinberger. Read 15 December 2026. **Nothing copied:** install with npm or Homebrew.

## What it does

A command line and TypeScript runtime for calling MCP servers **without an agent in the loop**. It reads your own MCP config and imports the servers already set up in Claude Code and Claude Desktop, Cursor, Codex, Windsurf, OpenCode and VS Code, so the same tools work from a terminal, a script or CI.

| Command | Does |
|---|---|
| `mcporter list <server>` | Shows a server's tools as TypeScript-style signatures |
| `mcporter call <server>.<tool> key=value` | Calls one tool; `--json` for scripts; `mcporter resource` reads resources |
| `--http-url`, `--stdio` | One-off servers with no config |
| `mcporter auth`, `mcporter vault` | Completes OAuth and stores tokens (encrypt at rest with `MCPORTER_VAULT_PASSWORD`) |
| `mcporter generate-cli` | Turns a server into its own small CLI |
| `mcporter emit-ts` | Typed TypeScript client for a server |
| `mcporter record`, `mcporter replay` | Captures an MCP session and replays it, for tests |

It speaks stdio, Streamable HTTP and legacy SSE.

## When to use it

- Testing an MCP server before adding it to Claude Code, or debugging one that misbehaves.
- Scripting a connector's tools in a cron job or pipeline (for example a nightly export) without spending model tokens.
- Giving an agent that has no MCP support (or a subagent with a small context) a plain CLI instead of a full tool list.
- The skill that teaches an agent to use it is in [`skills/openclaw-skills/mcporter`](../../skills/openclaw-skills/NOTES.md).
- **Not** an MCP server itself.

## Setup

```bash
npx mcporter --version                      # no install
npm install -g mcporter                      # Node 24+
npx mcporter list https://mcp.context7.com/mcp --brief
```

A project config lives in `config/mcporter.json`:

```json
{ "mcpServers": { "context7": { "url": "https://mcp.context7.com/mcp" } } }
```

- **Auth:** per server; OAuth tokens go into MCPorter's vault. Set `MCPORTER_VAULT_PASSWORD` so they are encrypted.
- **Data:** only what the servers you call send and receive.

## Limits

- Imported configs can include servers with write tools; `mcporter call` runs them with no approval prompt. Check the tool before calling it from a script.

**Not tested here.** Read the README and docs; nothing installed.
