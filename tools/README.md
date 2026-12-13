# Tools

MCP servers, CLIs and scripts that agents call. A folder holds either the tool's code (copied with its licence, or our own) or, when the tool installs from npm, pip or a release, only a `NOTES.md` with setup, permissions and limits.

Adding one? Use [`../docs/templates/NOTES-link-only.md`](../docs/templates/NOTES-link-only.md) for install-only tools.

## MCP servers

Servers that give an agent access to an app or service.

| Folder | What it does | Transport / install | Auth | Source |
|---|---|---|---|---|
| *(none yet)* | | | | |

## CLIs and scripts

Command-line tools and scripts an agent runs from the shell.

| Folder | What it does | Stack | Source |
|---|---|---|---|
| *(none yet)* | | | |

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
