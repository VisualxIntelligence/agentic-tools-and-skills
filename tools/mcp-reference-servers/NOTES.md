# MCP reference servers — notes

**Source:** [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) @ `172e0d5` (11 December 2026). Licence in transition from MIT to Apache-2.0: new contributions are Apache-2.0, older ones stay MIT until their authors agree (see the repo's `LICENSE`). Read 15 December 2026. **Nothing copied:** each server installs with `npx` or `uvx`.

## What it does

The seven servers kept by the MCP project to show the protocol and its SDKs:

| Server | Package | Does | Writes? |
|---|---|---|---|
| Filesystem | `@modelcontextprotocol/server-filesystem` | Read, write, move and search files inside the folders you allow | **Yes** |
| Git | `mcp-server-git` | Read, search and change a Git repository (status, diff, log, commit, branch) | **Yes** |
| Fetch | `mcp-server-fetch` | Fetch a URL and convert it to Markdown; refuses private and cloud-metadata addresses, honours robots.txt, 5 MiB cap | No |
| Memory | `@modelcontextprotocol/server-memory` | A knowledge graph kept in a local file | Yes (its own file) |
| Sequential Thinking | `@modelcontextprotocol/server-sequential-thinking` | A scratchpad tool for step-by-step reasoning | No |
| Time | `mcp-server-time` | Current time and time-zone conversion | No |
| Everything | `@modelcontextprotocol/server-everything` | A test server that exercises every MCP feature | No |

The old servers (GitHub, Slack, Postgres, Google Drive, Puppeteer, Brave Search and others) are archived in `servers-archived`; several have official replacements from the vendors. **To find a server for an app, search the [MCP Registry](https://registry.modelcontextprotocol.io/)**, not this repo.

## When to use it

- **Fetch** and **Time** are safe to add anywhere. **Filesystem** and **Git** are handy for agents that lack file or Git access (desktop chat apps); Claude Code already has both built in.
- **Everything** is for testing an MCP client you are building, or for learning the protocol with [`tools/mcporter`](../mcporter/NOTES.md).
- **Not production software.** The README calls them educational reference implementations; check security for your own use.

## Setup

```bash
claude mcp add fetch -- uvx mcp-server-fetch
claude mcp add time -- uvx mcp-server-time --local-timezone=Asia/Qatar
claude mcp add fs -- npx -y @modelcontextprotocol/server-filesystem "C:/path/you/allow"
```

- **Auth:** none.
- **Data:** Fetch makes outbound requests to the URLs the agent picks; the others stay local.

## Limits

- Filesystem only protects the folders you list; list the narrowest one.
- Memory's graph is one local JSON file with no encryption.

**Not tested here.** README and server docs read; nothing installed.
