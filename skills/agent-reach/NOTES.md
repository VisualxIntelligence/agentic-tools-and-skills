# agent-reach — notes

**Source:** [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) @ `3bf3f00` (12 December 2026), the `agent_reach/skill/` folder. MIT, © 2025 Agent Eyes ([LICENSE](LICENSE)). Copied 13 December 2026. `SKILL.md` is written mostly in Chinese; upstream ships an English version as `SKILL_en.md` (see Using it).

## What it does

Read-only access to platforms an agent's own search and fetch can't reach well, through one CLI, `agent-reach`, that returns one line of JSON per call:

- **Platforms:** X/Twitter, Reddit, YouTube subtitles and transcripts, GitHub, LinkedIn and Boss Zhipin job posts, Xiaohongshu, Bilibili, V2EX, Xueqiu stock quotes and others (`agent-reach channels` lists actions and arguments).
- **Order of preference:** use the Agent Reach MCP tools if mounted; otherwise try the agent's own search and fetch for public content first; use a channel only when that falls short.
- **Never signs in for you:** `NEED_LOGIN` opens a browser for you to log in yourself; the agent never asks for passwords. On `PLATFORM_BLOCKED` (captcha, risk control) it stops instead of switching accounts or backends. `RATE_LIMITED` pauses the channel.
- Results come back as `items` with title, URL, author, date and text, plus the raw data.

## When to use it

- Research and monitoring across social platforms: what people say about a story, a product or a company; transcripts of YouTube videos; job-market scans.
- Chinese platforms (Xiaohongshu, Bilibili, Xueqiu) that Western tools barely cover.
- **Not for** posting or acting on accounts: it is read-only by design. **Not for** pages a plain fetch can read.

## Requirements

- Install **from GitHub only**: `uv tool install https://github.com/Panniantong/Agent-Reach/archive/refs/tags/v1.6.0.zip`, then `agent-reach setup`. **The PyPI package named `agent-reach` is a different project** (upstream's `llms.txt` says so): do not `pip install agent-reach`.
- `agent-reach add <channel>` installs what a channel needs (Node.js, OpenCLI, a browser, ffmpeg, a browser extension).
- Channels that need an account use **your** login through a browser window; platform terms on automated reading apply to you. Treat stored sessions as credentials.

## Using it

Install the skill (see [`../README.md`](../README.md#installing-a-skill)). For English instructions, swap the files in your installed copy: rename `SKILL_en.md` to `SKILL.md`. Then: "Find what Reddit and X are saying about this product launch this week, with links" or "Get the transcript of this YouTube video."

**Not tested here.** Files copied and read; the CLI was not installed.

## Changes from upstream

- **Copied.** `agent_reach/skill/`: `SKILL.md`, `SKILL_en.md` and `references/`. Unchanged.
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
- **Earlier decision.** motion-tools-and-skills listed Agent-Reach as reference only because it was out of scope for motion design. Research is in scope here.
