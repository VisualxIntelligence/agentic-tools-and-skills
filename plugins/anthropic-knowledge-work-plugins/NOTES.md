# Anthropic knowledge-work plugins — notes

**Source:** [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) @ `ac1fedc` (8 December 2026). Apache-2.0, © Anthropic. Read 13 December 2026. **Nothing copied:** install from the marketplace; the plugins update upstream.

## What it adds

Anthropic's marketplace `knowledge-work-plugins`: plugins that make Claude a specialist for a role, each bundling skills, slash commands and MCP connectors (`.mcp.json`) to the tools that role uses. About 256 skills in total.

| Group | Plugins |
|---|---|
| Roles | `sales`, `marketing`, `finance`, `legal`, `human-resources`, `customer-support`, `operations`, `product-management`, `engineering`, `design`, `data`, `bio-research`, `small-business` |
| Work tools | `productivity`, `enterprise-search`, `pdf-viewer`, `cowork-plugin-management` |
| Partner-built | `apollo`, `brand-voice`, `common-room`, `slack`, `zoom-plugin` |

**Already on this account:** `brand-voice`, `design`, `engineering`, `finance`, `marketing`, `pdf-viewer`, `product-management`, `productivity` and `cowork-plugin-management` appear in this account's installed skills (checked 13 December 2026). Don't install them twice.

## When to use it

- Giving a team a role kit in Claude: a sales team's call prep and pipeline review, a support team's triage, a legal team's contract review.
- As examples of well-built plugins when writing our own: each plugin's `skills/`, `commands/` and `.mcp.json` show the shape.
- The vault this came from sells a sales plugin wired into a client's CRM; the connectors in `.mcp.json` are where that wiring happens.

## Install

```text
/plugin marketplace add anthropics/knowledge-work-plugins
/plugin install sales@knowledge-work-plugins
```

In the Claude apps, plugins from this marketplace can be added from the plugin directory.

## What to check

- **Connectors:** each plugin's `.mcp.json` names the MCP servers it expects (CRM, project tracker, warehouse). They need their own sign-in and give Claude the access that sign-in has.
- **Overlap:** role plugins carry many broad skills ("write content", "review a contract"). Check them against skills already installed before adding more; see [`../../docs/choosing-a-skill.md`](../../docs/choosing-a-skill.md).

**Not tested here.** Tree and marketplace file read; nothing installed from this session.
