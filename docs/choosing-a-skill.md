# Choosing a skill

The repo will collect skills that do similar jobs on purpose: each is kept for a strength the others lack. **Installing them all at once is the mistake.** The agent picks a skill by its description, and when several descriptions claim the same job, which one runs is unpredictable. This page names one default per job, says when to use the others instead, and suggests a starter set to keep installed.

Update it whenever a skill is added that overlaps with one already here. Also check new skills against those already installed on the account, so no two share a name.

## One default per job

| Job | Default | Use instead when… |
|---|---|---|
| **Scrape, crawl or extract data from a website** | [`scrapling-official`](../skills/scrapling-official/NOTES.md) | you are signed in to the site as yourself and need to click through it → a browser tool (Claude in Chrome, the built-in browser); the site has an API or export → use that |
| **Build or run Dify workflow and chatflow apps** | [`difyctl`](../skills/difyctl/NOTES.md) | — |

## Starter set

The skills worth keeping installed in `~/.claude/skills/` at all times. Keep it short; install the rest per project.

| Skill | Why it stays installed |
|---|---|
| *(none yet)* | |

## Harmless overlaps

Skills that share a topic but not a trigger, so both can be installed.

- **`scrapling-official` with the [`scrapling-mcp`](../tools/scrapling-mcp/NOTES.md) server.** The skill carries the MCP guide in `references/mcp-server.md`, so the two work together.
- **`difyctl` with the [Dify MCP endpoint](../tools/dify/NOTES.md).** The skill is written for both; with both present it prefers difyctl.
