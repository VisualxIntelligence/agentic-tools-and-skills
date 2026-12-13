# Plugins

Claude Code plugins: a folder with `.claude-plugin/plugin.json` that bundles skills, slash commands, subagents, hooks and MCP servers so they install together. Marketplaces (a repo with `.claude-plugin/marketplace.json` listing several plugins) go here too.

A folder holds either the plugin as published (copied with its licence, or our own) or only a `NOTES.md` with the install command, what it adds and what it changes.

| Plugin | Adds | Install | Source |
|---|---|---|---|
| *(none yet)* | | | |

## Installing a plugin

From a marketplace on GitHub, inside Claude Code:

```text
/plugin marketplace add <owner>/<repo>
/plugin install <plugin-name>@<marketplace-name>
```

From a folder in this repo, add the repo itself as a marketplace once a `marketplace.json` exists here, or copy the plugin's skills and agents into `~/.claude/` by hand.

## What every plugin's `NOTES.md` records

- Every skill, command, agent, hook and MCP server the plugin adds, by name.
- **Hooks in particular:** what each runs and when. A hook runs shell commands on every matching event without asking.
- Overlaps with skills already in [`../skills/`](../skills/README.md) or on the account, so two skills with the same job are not installed together.
