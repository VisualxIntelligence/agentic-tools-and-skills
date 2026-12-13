# Activepieces — notes

**Source:** [activepieces/activepieces](https://github.com/activepieces/activepieces) @ `d04eb57` (13 December 2026). **MIT** for the community edition; `packages/ee/` and `packages/server/api/src/app/ee/` are under a commercial licence. Read 13 December 2026. **Nothing copied:** self-host with Docker or use Activepieces Cloud.

## What it does

An open-source Zapier/n8n-style automation platform (flows of triggers and actions across 280+ apps, called "pieces"), with AI agents and a **built-in MCP server**.

- **MCP for building:** connect a client to `https://<your-instance>/mcp/platform` (every project you can open; the client picks one with `ap_set_project_context`) or `/mcp` (one project). Sign-in is OAuth in the browser. The agent can build flows, manage tables and test automations in plain language.
- **Pieces as MCP tools:** every piece is also available as an MCP server for Claude, Cursor or Windsurf.

## When to use it

- Automations that should keep running without an agent session: a new lead gets a text in 60 seconds (the vault this came from sells exactly that), form → CRM → Slack, scheduled reports.
- Letting Claude build and maintain those flows over MCP while a non-developer can still read them in the visual editor.
- **Compared with Dify ([`tools/dify`](../dify/NOTES.md)):** Dify is for LLM apps and RAG; Activepieces is for app-to-app automation with AI steps.

## Setup

Self-host with Docker (see upstream docs) or use Activepieces Cloud, then add the MCP server:

```json
{ "mcpServers": { "activepieces": { "url": "https://your-instance.com/mcp/platform" } } }
```

- **Auth:** OAuth on first use; the client gets the access of the signed-in user.
- **Writes:** flows the agent builds can send messages, create records and call paid APIs once switched on. Review a flow before turning it on.
- **Licence:** the MIT parts can be self-hosted for clients; enterprise features in the `ee` folders need a paid licence.

**Not tested here.** Docs read; nothing installed.
