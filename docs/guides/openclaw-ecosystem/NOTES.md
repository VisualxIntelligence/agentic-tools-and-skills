# The OpenClaw ecosystem and MCP: what each piece is and what we took — notes

Our own write-up (MIT). From a 12-link list ("All of this costs $0") surveyed on 15 December 2026. Commits and licences are in [`SOURCES.md`](../../../SOURCES.md), rows 44–52.

## Verdict per link

| Link | What it is | Licence | Taken into this repo |
|---|---|---|---|
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | Personal AI assistant on your own machine, reached through WhatsApp, Telegram, Slack and 20+ chat apps; local Gateway, memory, schedules, skills, plugins, MCP | MIT (OpenClaw Foundation) | Notes: [`starters/openclaw`](../../../starters/openclaw/NOTES.md). **20 of its 52 bundled skills copied:** [`skills/openclaw-skills`](../../../skills/openclaw-skills/NOTES.md) |
| [openclaw.ai](https://openclaw.ai) | Site, installers, quick start | — | Install lines in the starter notes |
| [openclaw/clawhub](https://github.com/openclaw/clawhub) | The public registry for OpenClaw skills, plugins and agent templates (web app and `clawhub` CLI) | MIT | This page only (see below) |
| [openclaw/openclaw-enterprise](https://github.com/openclaw/openclaw-enterprise) | A control plane for deploying and managing agents on Kubernetes ("Kubernetes for agents") | MIT (© OpenAI) | This page only |
| [openclaw/clawrouter](https://github.com/openclaw/clawrouter) | An API gateway: one scoped key in front of many model and tool providers, with budgets, revocation, retention rules and usage metering | MIT | This page only |
| [openclaw/crabbox](https://github.com/openclaw/crabbox) | Spare computers for coding agents: local containers, VMs or cloud boxes for tests and builds, any OS | MIT | **Two skills copied:** [`skills/crabbox-skills`](../../../skills/crabbox-skills/NOTES.md) |
| [openclaw/Peekaboo](https://github.com/openclaw/Peekaboo) | macOS screen capture, Accessibility inspection and UI automation, as a CLI and an MCP server | MIT | **Skill copied:** [`skills/peekaboo`](../../../skills/peekaboo/NOTES.md) (macOS only) |
| [openclaw/mcporter](https://github.com/openclaw/mcporter) | Call any MCP server from the shell or TypeScript; generate a CLI or typed client from it | MIT | Notes: [`tools/mcporter`](../../../tools/mcporter/NOTES.md); its skill is in `openclaw-skills` |
| [VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | A filtered index of about 5,300 ClawHub skills in 30 categories | MIT | This page only (it holds links, not skills) |
| [ollama.com](https://ollama.com) | Runs open models on your own machine; also sells a hosted model API (Ollama Cloud) | — | Ollama set-up in the starter notes |
| [modelcontextprotocol.io](https://modelcontextprotocol.io) | The protocol's site and docs | — | — |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | The seven reference servers (Filesystem, Git, Fetch, Memory, Sequential Thinking, Time, Everything) | MIT → Apache-2.0 transition | Notes: [`tools/mcp-reference-servers`](../../../tools/mcp-reference-servers/NOTES.md) |

## What "$0" means

The software is free. **Hosted models are not:** Claude, GPT and Gemini bill per token or need a subscription, and Ollama Cloud has paid plans. Running a local model through Ollama is free but needs a GPU large enough for a model that calls tools reliably. Cloud boxes in Crabbox bill through their provider.

## ClawHub and the awesome list

ClawHub is an open registry: anyone can publish. **VoltAgent's list excluded 373 skills as malicious** (identified by published security audits), plus about 4,000 spam, 1,000 duplicates and 900 crypto or finance skills, before listing the rest. ClawHub runs its own checks (it compares what a skill declares against what it does), but a listing is not a review.

Before installing any community skill, in OpenClaw or Claude:

1. Read the whole `SKILL.md` and every script it ships. Look for downloads (`curl … | sh`), encoded strings, and instructions to send files, keys or chat history anywhere.
2. Check its declared binaries and environment variables against what you expected for the job.
3. Prefer skills from known publishers, pin the version (`clawhub pin <skill>`), and install per project rather than globally.

The format is the same `SKILL.md` folder Claude uses, so the list is a fair place to look for ideas; when something is worth having here, it goes through [`CONTRIBUTING.md`](../../../CONTRIBUTING.md) like everything else.

## Enterprise and ClawRouter: when they matter

- **OpenClaw Enterprise** deploys agents as managed workloads on Kubernetes (local k3d, any cluster or Amazon EKS), with revisions, presets, drivers and a browser console. It needs Docker or Podman, kubectl, Helm, Go and Node 24. Worth a look only for running many agents for a team; nothing in it is a skill.
- **ClawRouter** puts one policy-scoped key in front of many providers (OpenAI- and Anthropic-compatible routes, provider-native passthrough) with budgets, revocation, retention rules and usage reports. It runs as a Cloudflare Worker or self-hosted with Docker. Useful when several people or agents share model keys; for one person it adds a service to run.

Both copy internal contributor skills (`autoreview`, `deslop`, `spec`) that call OpenClaw's own shared skill install; none were copied.

## MCP in one paragraph

MCP is the open protocol that lets an agent use tools and data from other apps: a server exposes tools, resources and prompts; a client (Claude Code, the Claude apps, OpenClaw, Cursor) calls them over stdio or Streamable HTTP. The [MCP Registry](https://registry.modelcontextprotocol.io/) lists published servers; the `servers` repo now keeps only the reference set. [`tools/mcporter`](../../../tools/mcporter/NOTES.md) is the quickest way to try a server from the shell before adding it to an agent.
