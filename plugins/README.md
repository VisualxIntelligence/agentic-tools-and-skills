# Plugins

Claude Code plugins: a folder with `.claude-plugin/plugin.json` that bundles skills, slash commands, subagents, hooks and MCP servers so they install together. Marketplaces (a repo with `.claude-plugin/marketplace.json` listing several plugins) go here too.

A folder holds either the plugin as published (copied with its licence, or our own) or only a `NOTES.md` with the install command, what it adds and what it changes.

| Plugin | Adds | Install | Source |
|---|---|---|---|
| [`anthropic-knowledge-work-plugins/`](anthropic-knowledge-work-plugins/NOTES.md) | Role plugins (sales, legal, finance, HR, support, data…) with skills, commands and MCP connectors; several already on this account | `/plugin marketplace add anthropics/knowledge-work-plugins` | anthropics (Apache-2.0) |
| [`anthropic-financial-services/`](anthropic-financial-services/NOTES.md) | 19 finance plugins: desks, single-job agents (pitch, earnings, KYC, month-end), LSEG and S&P Global data | `/plugin marketplace add anthropics/financial-services` | anthropics (Apache-2.0) |
| [`deeptutor/`](deeptutor/NOTES.md) | **Copied.** 3 skills for DeepTutor, a self-hosted AI tutor: setup, RAG knowledge bases with retrieval evaluation, CLI | Copy the skills into `~/.claude/skills/` | HKUDS (Apache-2.0) |
| [`impeccable/`](impeccable/NOTES.md) | UI design skill, 5 review subagents and **hooks on every edit** | `/plugin marketplace add pbakaus/impeccable` | pbakaus (Apache-2.0) |
| [`text-to-cad/`](text-to-cad/NOTES.md) | 9 CAD skills: parametric parts, drawings, FEA, KiCad, slicing, Blender renders, robot descriptions | `/plugin marketplace add earthtojake/text-to-cad` | earthtojake (MIT) |
| [`openseo/`](openseo/NOTES.md) | 12 SEO skills and the OpenSEO MCP (keywords, audits, local SEO, reports) | `/plugin marketplace add every-app/open-seo` | every-app (MIT) |
| [`nanolize/`](nanolize/NOTES.md) | 4 skills and an MCP server that rewrite a repo into a smaller one with the same behaviour, checked against the original; a mode for repos that render a film. WSL2 on Windows; heavy on tokens | `claude plugin marketplace add https://github.com/NVlabs/nanolize.git` | NVlabs (Apache-2.0) |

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
