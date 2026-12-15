# OpenClaw — notes

**Source:** [openclaw/openclaw](https://github.com/openclaw/openclaw) @ `46f53bb` (15 December 2026), version 2026.12.11. MIT, © 2026 OpenClaw Foundation. Read 15 December 2026. **Nothing copied here:** it installs with its own installer or npm. Twenty of its bundled skills are copied in [`skills/openclaw-skills`](../../skills/openclaw-skills/NOTES.md).

## What it does

A personal AI assistant that runs on your own computer and answers in the chat apps you already use: WhatsApp, Telegram, Slack, Teams, Discord, Signal, iMessage, Google Chat and about 20 more, plus a web Control UI, a terminal UI and apps for macOS, iOS, Android and Windows. A local **Gateway** holds sessions, memory, credentials, tools, schedules and channel connections. The model and the agent harness are plugins: Claude, Codex, OpenAI-compatible APIs or local models through Ollama. Skills (`SKILL.md` folders, the same format as Claude's), plugins and MCP servers extend it; ClawHub is its public registry.

It is run by the OpenClaw Foundation, a US non-profit, and has no paid tier or hosted service.

## When to use it

- An always-on assistant reachable from your phone's chat apps (WhatsApp or Telegram), working on your own machine with scheduled jobs and memory.
- Running a local model through Ollama for private, no-cost work.
- **Not** a replacement for Claude Code or the Claude apps for project work: those already cover coding, documents and connectors in this repo's workflow. OpenClaw adds the chat-app front door and the always-on Gateway.
- **Not for newsroom or client data without a review first:** inbound chat messages are untrusted input to an agent that can run tools on the host.

## Setup

```powershell
# Windows: the Windows Hub app is recommended (openclaw/openclaw-windows-node releases); or in PowerShell:
iwr -useb https://openclaw.ai/install.ps1 | iex
```

```bash
# macOS / Linux / WSL2 (or npm with Node 24.22.1+: npm install -g openclaw@latest)
curl -fsSL https://openclaw.ai/install.sh | bash
openclaw onboard --install-daemon
openclaw gateway status && openclaw dashboard
```

Read either install script before piping it into a shell, or use the npm route.

**Local models with Ollama** (no API cost):

```bash
ollama pull <model>          # a tool-calling model that fits your GPU
openclaw onboard             # choose Ollama; base URL http://127.0.0.1:11434 (no /v1: it breaks tool calls)
```

- **Auth:** model keys, chat-app logins and OAuth tokens are stored on your machine. Check each model provider's terms before connecting a subscription login rather than an API key.
- **Data:** prompts go to the model provider and the chat platforms you connect. The daily update check is on by default and sends version, platform and an approximate location; set `update.checkOnStart: false` to stop it. Feature statistics are opt-in.

## Limits

- **Security is on you.** Tools run on the host for the main session unless you configure a sandbox; unknown senders on DM channels must be approved (`openclaw pairing approve <channel> <code>`). Read the upstream security guide and exposure runbook before opening the Gateway beyond localhost.
- **ClawHub skills are third-party code.** See [`docs/guides/openclaw-ecosystem`](../../docs/guides/openclaw-ecosystem/NOTES.md#clawhub-and-the-awesome-list).
- **"$0" means the software.** Hosted models are billed by their providers; only local models through Ollama are free to run, and they need a capable GPU for tool use.
- It moves fast (a dated release most days).

**Not tested here.** README and docs read; nothing installed.
