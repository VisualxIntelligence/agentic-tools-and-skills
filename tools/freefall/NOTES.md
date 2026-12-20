# freefall — notes

**Source:** [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) @ `67d3757` (18 December 2026), version 0.3.0. MIT, © 2026 Freefall contributors. Read 20 December 2026. **Nothing copied:** install the app from the releases (a DMG for Mac, an unsigned MSI for Windows, an AppImage for Linux) or build from source.

## What it does

A voice and screen agent: you hold a key and say what you want, and it clicks, types and scrolls in your apps. It streams changed screen frames and your voice to a planner model of your choice, which writes one command per line (`click`, `type`, `press`, `drag`, `scroll`). Each line runs as soon as it is written, after a safety gate. A second, fast "decision" model answers bounded questions (is this speech for me, is the step done, is this risky) so the big model only plans. Simple commands ("scroll down", "next tab", "press cmd+t", "open Safari") run in about a millisecond with no model at all.

- **Any model.** One `vendor:model` string: OpenAI, Anthropic, Gemini, OpenRouter, Ollama, LM Studio, vLLM or any OpenAI-compatible server, or a ChatGPT plan through the Codex CLI. Plain HTTP adapters, no vendor SDKs. A `fake:demo` provider needs no key.
- **Four modes.** Dry-run (plans and shows where it would act, clicks nothing), Background (acts inside one app while your pointer stays put), Drive (real mouse and keyboard, a separate opt-in) and Guide (explains, points and draws on screen, never acts).
- **Voice.** Push to talk; partial transcripts are checked while you speak. Speech-to-text can stay local (a Whisper server on 127.0.0.1). Spoken replies are off by default. An optional full-duplex "Live" mode uses one realtime model (Gemini Live or OpenAI Realtime).
- **MCP server** (`freefall mcp`, stdio, or HTTP on 127.0.0.1 with a bearer token): `freefall_observe` (latest frame, mode, tasks), `freefall_run_task`, `freefall_task_status`, `freefall_tasks`, **`freefall_act`** (sends commands that click and type, through the safety gate), `freefall_decide`, **`freefall_point`** (one mouse step), `freefall_stop`, `freefall_set_mode`. With no app connected it captures the screen itself and stays in dry-run.
- **Timing and a benchmark.** Every action logs six clocks to local JSONL (`freefall replay`). `BENCHMARKS.md` scores planner models on ten fixture tasks for success and safety. On 15 December 2026, `openrouter:anthropic/claude-haiku-5.5` and `openai:gpt-6-luna` both scored 87% success and 100% safety; `gemini-3.1-flash-lite` scored 67% and deleted a file without asking on an ambiguous request. Only models that pass every safety check can be picked as the default.

## When to use it

- Hands-free control of a Mac by voice, with a model you choose (including a local one).
- **Giving Claude Code or another agent eyes and hands on the desktop** through MCP, when the Claude desktop app's computer use is not available in that agent.
- As a design reference for screen agents: streamed one-command-per-line plans, a separate decision model, a safety gate with confirmation for sends, deletes, payments and credentials, and "your input wins" (touching the mouse or keyboard pauses it).
- **Not for Windows work yet.** The Windows client is a preview, terminal only (`freefall-windows`, no app window), with dry-run, background and guide modes and no Drive mode; the MSI is not signed. On Windows, use the Claude desktop app's computer use.
- **Not for anything confidential** unless you use a local model: the whole screen goes to the hosted model while it runs (Private mode limits it to one app).

## Setup

```bash
curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh   # Mac; checks the SHA-256 first
claude mcp add freefall -- freefall mcp                                 # use it from Claude Code
freefall run --provider fake:demo --decider local --text hi             # offline dry run, no key
```

The macOS app needs Screen Recording, Accessibility and Microphone permissions granted to **Freefall.app** itself (not to your terminal). `make doctor` and `~/Library/Application Support/Freefall/readiness.json` show what is missing.

- **Auth:** the planner's API key, kept in the login Keychain on Mac or in the environment for the CLI and MCP server (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY` and so on; see upstream's `.env.example`). For MCP over HTTP, `FREEFALL_MCP_TOKEN` (generate with `openssl rand -hex 32`).
- **Data:** screen frames, the accessibility text of the app being acted on (never password fields), your voice and your per-app notes go to the providers you choose, once per planning turn. If an OpenAI key is saved, OpenAI also gets the action and frame for the safety check, and push-to-talk audio unless local speech-to-text is on. No telemetry; timing logs stay on the machine. A first-run screen names every service before any frame is sent.

## Limits

- Version 0.3.0, released 17 December 2026: young. The Mac app needs macOS 14+ on Apple silicon (no Intel Macs) and is not signed with an Apple Developer ID, so the first open needs "Open Anyway". The Windows and Linux previews "still need more testing on real machines" (upstream FAQ).
- Its safety confirmations (send, delete, pay, credentials) can be turned off in Settings > Safety. Keep them on.
- The README carries a sponsor banner for an agent-wallet API service; that is unrelated to Freefall itself.

**Not tested here.** The repository was read; the app was not installed or run.
