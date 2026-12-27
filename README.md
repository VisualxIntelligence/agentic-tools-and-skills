# agentic-tools-and-skills

Agent skills, subagents, tools, plugins, starters and prompts for getting real work done with AI agents (Claude Code, the Claude apps and the Agent SDK).

- **Skills:** `SKILL.md` folders that teach an agent one job well: research, writing, code, documents, automation, evals and publishing.
- **Agents and tools:** subagent definitions, MCP servers, CLIs and scripts the agent calls.
- **The standard it is held to:** every item says what it does, when to use it, what it needs, what was tested and under which licence.

Everything copied here keeps its upstream licence. Every folder has a `NOTES.md` that says what it does, when to use it, what it needs and what was changed. Where each piece came from is in [`SOURCES.md`](SOURCES.md).

## Start here

1. **Read [`docs/techniques.md`](docs/techniques.md).** The working rules for skills, subagents and tools that hold across everything here.
2. **Pick a skill** from the tables below, or from [`docs/choosing-a-skill.md`](docs/choosing-a-skill.md) (one default per job), and install it (see [Using a skill](#using-a-skill)).
3. **Adding something?** Follow [`CONTRIBUTING.md`](CONTRIBUTING.md): where it goes, the `NOTES.md` template, licence rules and the check to run before you commit.
4. **Check [`docs/reference-only.md`](docs/reference-only.md)** before reusing anything that isn't here: it lists useful material that could not be copied, and why.

## What's inside

| Folder | Holds |
|---|---|
| [`skills/`](skills/README.md) | Agent skills (`SKILL.md` + references, scripts, assets) |
| [`agents/`](agents/README.md) | Subagent definitions and multi-agent patterns |
| [`tools/`](tools/README.md) | MCP servers, CLIs and scripts that agents call |
| [`plugins/`](plugins/README.md) | Claude Code plugins and marketplaces: skills, commands, agents, hooks and MCP servers bundled to install together |
| [`starters/`](starters/README.md) | Agent apps, harnesses and project templates to build on |
| [`prompts/`](prompts/README.md) | System prompts, briefs and prompt patterns |
| [`docs/`](docs/README.md) | Method, guides, research and templates |
| [`scripts/`](scripts/check_repo.py) | `check_repo.py`: the repo's own consistency and secrets check |

## [`skills/`](skills/README.md) — agent skills

Nothing added yet. Skills are grouped by job in [`skills/README.md`](skills/README.md):

- **Research and analysis**
- **Writing and content**
- **Code and engineering**
- **Data, documents and files**
- **Automation and orchestration**
- **Evals, review and QA**
- **Publishing and selling skills**

When a skill lands, add a row here under its job with a link to its `NOTES.md`:

| Skill | Does |
|---|---|
| [`scrapling-official`](skills/scrapling-official/NOTES.md) | **Research.** Scrape and crawl websites with Scrapling: browser-fingerprinted HTTP, a stealth browser for bot-protected pages, adaptive parsing, spiders, and `--ai-targeted` cleaning against prompt injection |
| [`agent-reach`](skills/agent-reach/NOTES.md) | **Research.** Read-only access to X, Reddit, YouTube transcripts, GitHub, job sites and Chinese platforms through one CLI |
| [`aeo`](skills/aeo/NOTES.md) | **Research.** Measure and improve how answer engines (ChatGPT, AI Overviews, Perplexity, Claude) mention a brand, with honest, labelled numbers |
| [`treg-skills`](skills/treg-skills/NOTES.md) | **Research.** Six skills over the treg pay-per-call gateway: the gateway itself, a web-data fallback, competitor SEO and holiday-marketing teardowns, review analysis across 16 platforms, and a Claude Code memory mod |
| [`pipecat-pr-skills`](skills/pipecat-pr-skills/NOTES.md) | **Code.** Three git/PR skills from Pipecat: squash a messy branch, review comment prose, write PR descriptions |
| [`security-audit`](skills/security-audit/NOTES.md) | **Code.** Cloudflare's defensive security reviewer: diff reviews in a session or CI, multi-agent full audits, threat models |
| [`rattle-skills`](skills/rattle-skills/NOTES.md) | **Code.** Two skills from Anthropic's Rattle (research preview): write and prove Rattle programs, whose contracts are proved down to the x86 executable, and AnTT proofs |
| [`crabbox-skills`](skills/crabbox-skills/NOTES.md) | **Code.** Run tests and builds on a separate box (local container, VM or cloud) with Crabbox; free local quickstart first |
| [`nano-coding`](skills/nano-coding/NOTES.md) | **Code.** Rules that keep an agent's code small from the first pass: only what was asked, reuse first, flat files, one check, stop |
| [`docling`](skills/docling/NOTES.md) | **Documents.** Convert PDFs (scanned too), Office files, HTML and audio to Markdown or JSON, for reading, extraction and RAG |
| [`browser-use-skills`](skills/browser-use-skills/NOTES.md) | **Automation.** Five browser-use skills: drive a real browser, library and cloud references, isolated remote browsers, QA scoring |
| [`openclaw-skills`](skills/openclaw-skills/NOTES.md) | **Automation.** 20 skills from OpenClaw, one per CLI: mcporter, tmux, summarize, oracle, spike, diagrams, Python and Node debuggers, PDFs, Whisper, ElevenLabs, Gemini, Google Workspace, mail, Notion, Obsidian, Trello, X, feeds |
| [`peekaboo`](skills/peekaboo/NOTES.md) | **Automation.** See and drive macOS apps through screenshots and the Accessibility tree; CLI and MCP server (macOS only) |
| [`difyctl`](skills/difyctl/NOTES.md) | **Automation.** Build, test and publish Dify Workflow and Chatflow apps and run any Dify operation, through difyctl or Dify's MCP tools, with human approval at each stage |
| [`prompt-factory`](skills/prompt-factory/NOTES.md) | **Writing.** Long, reusable role prompts for Projects, GPTs, Gems and agents: 69 presets, four output formats, a quality check; asks 5–7 questions first |

## [`agents/`](agents/README.md) — subagents

Nothing added yet. Subagent definitions (`<name>.md` with frontmatter) and the patterns for using them together (orchestrator and workers, critic loops, parallel research).

## [`tools/`](tools/README.md) — MCP servers, CLIs and scripts

Grouped in [`tools/README.md`](tools/README.md) as MCP servers, CLIs and scripts, evals and testing, and memory and context.

**MCP servers**

- [`scrapling-mcp/`](tools/scrapling-mcp/NOTES.md): scraping and a stealth browser as 17 MCP tools, with hidden-text cleaning; stdio, or HTTP only with a token.
- [`firecrawl/`](tools/firecrawl/NOTES.md): web pages to Markdown for agents, cloud (with a free keyless tier) or local; AGPL server.
- [`activepieces/`](tools/activepieces/NOTES.md): automation platform whose built-in MCP lets Claude build and test flows across 280+ apps.
- [`changedetection-io/`](tools/changedetection-io/NOTES.md): page-change monitoring with a built-in MCP server, read and write tools split.
- [`dify/`](tools/dify/NOTES.md): Dify's MCP endpoint and the difyctl CLI for running and building Dify apps, and the licence terms for self-hosting Dify.
- [`mcp-reference-servers/`](tools/mcp-reference-servers/NOTES.md): the seven official MCP reference servers (Filesystem, Git, Fetch, Memory, Sequential Thinking, Time, Everything); where to find the rest.
- [`treg/`](tools/treg/NOTES.md): one token and MCP server for about 4,400 pay-per-call tools from 150+ providers, with keys added on treg's server; also a CLI, a Claude Code plugin and a self-hostable team key vault.
- [`freefall/`](tools/freefall/NOTES.md): a voice and screen agent for the Mac with any model, and an MCP server that lets Claude Code see the screen and click through its safety gate; Windows in preview.

**CLIs**

- [`mcporter/`](tools/mcporter/NOTES.md): call any MCP server from the shell or a script, reusing the configs already set up in Claude Code; generate CLIs and typed clients.
- [`playwright-cli/`](tools/playwright-cli/NOTES.md): test and record web pages from the shell, with small page snapshots made for agents, network faking and walkthrough video.

## [`plugins/`](plugins/README.md) — Claude Code plugins

Most install from their own marketplaces, so this repo keeps notes; DeepTutor's is copied.

- [`deeptutor/`](plugins/deeptutor/NOTES.md): copied. Setup, knowledge-base and CLI skills for the DeepTutor AI tutor.

- [`anthropic-knowledge-work-plugins/`](plugins/anthropic-knowledge-work-plugins/NOTES.md): Anthropic's role plugins (several already on this account).
- [`anthropic-financial-services/`](plugins/anthropic-financial-services/NOTES.md): Anthropic's finance plugins and single-job agents.
- [`impeccable/`](plugins/impeccable/NOTES.md): UI design review with subagents and hooks that run on every edit.
- [`text-to-cad/`](plugins/text-to-cad/NOTES.md): physical parts, drawings, KiCad and print preparation.
- [`openseo/`](plugins/openseo/NOTES.md): SEO research and audits through OpenSEO's MCP.
- [`nanolize/`](plugins/nanolize/NOTES.md): rewrite a repo into a smaller one that behaves the same, with the evidence; needs WSL2 on Windows and spends a lot of tokens.

## [`starters/`](starters/README.md) — templates to build on

- [`openclaw/`](starters/openclaw/NOTES.md): notes. The open-source personal assistant that answers in your chat apps, with local models through Ollama; install, security and what "$0" covers.

## [`prompts/`](prompts/README.md) — prompts and briefs

Nothing added yet.

## [`docs/`](docs/README.md) — method, guides and research

**Method**

- [`techniques.md`](docs/techniques.md): the working rules for skills, subagents and tools.
- [`choosing-a-skill.md`](docs/choosing-a-skill.md): one default skill per job, and a starter set to keep installed.
- [`reference-only.md`](docs/reference-only.md): useful material that could **not** be copied (no licence, or third-party content), with where to find it.

**Guides**

- [`guides/open-source-apps-for-agents/`](docs/guides/open-source-apps-for-agents/NOTES.md): 43 open-source apps from the "GitHub Repo Offer Vault": what each is, whether its licence lets you run it for clients, and how an agent connects (MCP, skill, plugin, API).
- [`guides/claude-opus-5-6/`](docs/guides/claude-opus-5-6/NOTES.md): working with Claude Opus 5.6: which effort level, Opus or Sonnet, what breaks when an API app moves from 5.5, refusals and fallback, and prompt fixes with their side effects.
- [`guides/openclaw-ecosystem/`](docs/guides/openclaw-ecosystem/NOTES.md): the OpenClaw ecosystem and MCP: a verdict per link, what was copied, what "$0" means, and a checklist before installing ClawHub skills.
- [`guides/treg-gateway/`](docs/guides/treg-gateway/NOTES.md): treg's call-chaining recipes, how it packages one skill for eight agent platforms, its design notes for a credential-injecting tool proxy, and its rules for listing an API.

**Templates**

- [`templates/`](docs/templates/README.md): `NOTES.md` for copied and own items, a `SKILL.md` starter, a subagent starter and a `SOURCES.md` row.

## Using a skill

Copy a skill folder into `%USERPROFILE%\.claude\skills\` (Windows) or symlink it into `~/.claude/skills/` (macOS, Linux, WSL), then describe the job in Claude Code. For the Claude apps, zip the skill folder and upload it as a skill. Details in [`skills/README.md`](skills/README.md#installing-a-skill).

## What stays out of git

- Secrets: `.env` files, keys, tokens, `.claude/settings.local.json` and local MCP configs. Commit an `.env.example` or `*.example.json` with empty values instead.
- Agent run output: `runs/`, `outputs/`, transcripts and eval results.
- `node_modules/`, virtualenvs, packaged `.skill` / `.zip` builds, model weights and large media.

See `.gitignore`. [`scripts/check_repo.py`](scripts/check_repo.py) also scans for API keys before you commit.

## How the collection grew

Each survey is listed in full, with commits and licences, in [`SOURCES.md`](SOURCES.md).

| # | Date (2026) | Added |
|---|---|---|
| 0 | 13 Dec | Repo set up: folder layout, method, templates and the repo check |
| 11 | 27 Dec | Two rules in `techniques.md`, from a film-crew list shared with motion-tools-and-skills: make a local server prove it is yours before sending it a key, and give any app that runs code a safe mode. The tools themselves went to the motion repo |
| 10 | 25 Dec | A guide to working with Claude Opus 5.6 (effort, cost, migration, refusals, prompt fixes), from an X article checked against Anthropic's documentation; its motion section went to motion-tools-and-skills |
| 9 | 23 Dec | From a list shared with motion-tools-and-skills: NVIDIA's nano-coding skill copied, and its nanolize repo-shrinking plugin as notes. The film version (nano-code2video), OpenTV, Google's GNM and the rest went to the motion repo |
| 8 | 22 Dec | Playwright CLI (Microsoft) as notes, and Anthropic's public skills repo reviewed, from a 20-repo "3D motion studio" list; the rest went to motion-tools-and-skills |
| 7 | 20 Dec | Rattle (anthropics/rattle), Anthropic's verified Rust-like language: its two skills (`rattle`, `antt`) copied as a pack |
| 6 | 20 Dec | Freefall (voice and screen agent with an MCP server) as notes; the same list's Bob (headless 3D modeller) went to motion-tools-and-skills |
| 5 | 18 Dec | From a six-link list shared with motion-tools-and-skills: prompt-factory copied from claude-code-skill-factory; its hook factory reviewed and not copied (it writes hooks in a format Claude Code does not read). Teardown, SeeCode and Factory went to the motion repo |
| 4 | 16 Dec | treg (superdesigndev/treg), the pay-per-call gateway for agent tools: six skills copied (gateway, web-access, rea-seo, rea-marketing, review-analysis, jev-memory), notes for the gateway, and a guide to its recipes, plugin packaging and design notes; its video and content skills went to motion-tools-and-skills |
| 3 | 15 Dec | The OpenClaw ecosystem and MCP (12 links): 20 OpenClaw skills, Peekaboo and two Crabbox skills copied; notes for OpenClaw, MCPorter and the MCP reference servers; a guide to the rest, with a ClawHub safety checklist |
| 2 | 13 Dec | The 41 other repos of "The GitHub Repo Offer Vault": five skills (Cloudflare security audit, browser-use, AEO, Docling, Agent-Reach), five plugin notes, three tool notes and a licence-and-entry-point guide to all 43 |
| 1 | 13 Dec | Scrapling (official scraping skill and MCP server) and Dify (difyctl skill, MCP endpoint and CLI notes); skill-tree and description rules added to `techniques.md` |

## Licences

**Our own writing** is [MIT](LICENSE) © 2026 Ahmed Albadri:

- This README, every `README.md` and `NOTES.md`, `SOURCES.md`, `CONTRIBUTING.md`, `CLAUDE.md`, everything in `docs/` that is not marked otherwise, and `scripts/`.
- Our own skills, agents and tools, where their `NOTES.md` says "Our own".

**Copied folders keep their upstream licence.** Each has its own `LICENSE` file, and [`SOURCES.md`](SOURCES.md) lists them all.

| Licence | Copied material |
|---|---|
| BSD-3-Clause | scrapling-official (© Karim Shoair) |
| BSD-2-Clause | pipecat-pr-skills (© Daily) |
| Apache-2.0 | plugins/deeptutor (HKUDS), rattle-skills (© 2026 Anthropic PBC) |
| MIT | openclaw-skills (© OpenClaw Foundation), peekaboo (© Peter Steinberger), crabbox-skills (© openclaw), security-audit (© Cloudflare, Inc.), browser-use-skills (© Gregor Zunic), aeo (© Blue Whale Software, LLC), docling (© The Docling Contributors), agent-reach (© Agent Eyes), prompt-factory (© Reza Rezvani) |
| Apache-2.0 + Additional Terms | treg-skills (© Superdesign Dev Pty Ltd; no hosted, managed or embedded service for third parties without permission) |
| Modified Apache-2.0 | difyctl (© LangGenius, Inc.; Apache-2.0 plus Dify's multi-tenant and logo conditions, which apply to self-hosting Dify) |

Third-party assets fetched by these tools at install or run time (packages, models, data) keep their own licences.
