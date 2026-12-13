# Dify (platform, MCP endpoint and difyctl) — notes

**Source:** [langgenius/dify](https://github.com/langgenius/dify) @ `1d0521d` (13 December 2026). **Modified Apache-2.0**, © 2025 LangGenius, Inc. Read 13 December 2026. **Nothing copied:** Dify runs from its Docker images; difyctl installs from Dify's GitHub releases. The agent skill is copied separately as [`skills/difyctl`](../../skills/difyctl/NOTES.md).

> **Licence caution.** Running Dify's source as a **multi-tenant service** (one tenant = one workspace) needs a written licence from LangGenius, and the **logo and copyright** in the web console must stay. Fine for one team's own install; check before serving several teams or clients from one install. LangGenius may change the licence.

## What it does

Dify is a self-hostable platform for building LLM apps: visual **workflows and chatflows**, agents, **RAG pipelines and knowledge bases**, model providers, and a plugin marketplace for tools and models. Apps are published as web apps or APIs. For agents it offers two ways in:

- **The MCP endpoint** on the Dify server, `https://<host>/openapi/v1/mcp` (Streamable HTTP, Bearer token). Five tools: `dify_find` (look up operations), `dify_read`, `dify_write`, `dify_destructive`, and `dify_skill` (returns the difyctl skill). Runs Workflow and Chatflow apps, manages plugins, model providers and tool credentials. Chat, agent and completion apps cannot be run over MCP yet.
- **difyctl**, a CLI with no built-in business commands: it downloads the server's operation catalogue and turns each operation into a command (`run.console_app.workflow` → `difyctl run console_app workflow`). JSON output, device-flow login.

## When to use it

- A team wants workflows, RAG and model access in one place with a visual editor that non-developers can maintain, and an agent that can build and run those apps.
- Exposing existing Dify apps to Claude Code or Claude apps as tools.
- **Not for** a single script or skill you could run directly in Claude Code; Dify is a server to host and maintain.

## Setup

**MCP endpoint.** Needs a Dify release with `/openapi/v1/mcp` and `OPENAPI_ENABLED=true` on the server, reachable over HTTPS. Create a personal access token (`dpat_…`) in Dify and choose which workspaces and apps it may use. Then:

```bash
claude mcp add --transport http dify "https://$DIFY_HOST/openapi/v1/mcp" --header "Authorization: Bearer $DIFY_TOKEN"
```

Or a config with placeholders (from upstream's `connectors/workbuddy/dify-mcp/mcp.json`):

```json
{ "mcpServers": { "dify": { "type": "http", "url": "https://${DIFY_HOST}/openapi/v1/mcp",
  "headers": { "Authorization": "Bearer ${DIFY_TOKEN}" } } } }
```

**difyctl.** Binaries are published on Dify's GitHub releases; upstream's installer is `cli/scripts/install-cli.sh` (macOS, Linux) or `install.ps1` (Windows), and `DIFY_VERSION` should match the server. Read the script before running it, or download the release asset directly. Then:

```bash
difyctl login --server https://dify.example.com --no-browser --no-wait   # then approve in a browser
difyctl login --resume
difyctl help --json
```

Scripts and CI can skip login with `DIFY_SERVER` and `DIFY_TOKEN`.

- **Auth:** a personal token acts as its owner within the workspaces and apps chosen for it, and is needed for plugins, model providers and human-input forms. A workspace token can only list and run apps. Give the narrowest that works.
- **Writes and deletes:** `dify_write` and `dify_destructive` change apps, plugins and credentials; destructive operations cannot be undone and have no prompt. Never put credential values in the chat; set them in Dify.
- **Data:** everything goes to your Dify server; model calls go wherever its model providers are configured.

## Limits

- Over MCP, plugin providers whose ids contain `/` cannot be described or configured (installing works).
- Results over the server's limit (40,000 characters by default) come back cut.
- Trigger-started workflows cannot be run once published; test the draft.
- Self-hosting means running Postgres, Redis, a vector store and workers: plan for upgrades and backups.

## Also in the repo, not copied

- **Six internal dev skills** in `.agents/skills/` (backend code review, OpenSpec, Cucumber/Playwright E2E, TanStack Query data fetching, Vitest testing, React component ownership). Each is scoped to Dify's own folders (`api/`, `web/`, `e2e/`) and routes to Dify's `AGENTS.md` files, so they do not work outside Dify. Their description style is in [`../../docs/techniques.md`](../../docs/techniques.md#11-rules-learnt-from-surveys).
- **dify-agent**: Dify's Pydantic AI agent runtime, part of the server.
- **connectors/**: packaging for Tencent's WorkBuddy and QwenWork hosts.

**Not tested here.** No Dify server was available, and running difyctl's remote install script was blocked in this session.
