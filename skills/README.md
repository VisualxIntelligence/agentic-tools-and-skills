# Skills

Agent skills: each folder is a complete skill (`SKILL.md` plus any `references/`, `scripts/`, `assets/` and `evals/`), either copied from its upstream repo with its licence or written here. Each has a `NOTES.md` with our summary: what it does, when to use it, what it needs, what was tested and what we changed.

> **Which to install?** Skills that do similar jobs make triggering unpredictable when installed together. See [`../docs/choosing-a-skill.md`](../docs/choosing-a-skill.md) for one default per job.

Adding one? See [`../CONTRIBUTING.md`](../CONTRIBUTING.md) and start from [`../docs/templates/SKILL.md`](../docs/templates/SKILL.md).

## Research and analysis

Web and document research, competitor and market briefs, source checking, summarising.

| Skill | Does | Needs | Source |
|---|---|---|---|
| [`scrapling-official`](scrapling-official/NOTES.md) | Scrape and crawl websites with Scrapling: HTTP with real browser fingerprints, a stealth browser that passes Cloudflare checks, adaptive parsing, concurrent spiders, prompt-injection cleaning, RAG feeding | Python 3.10+, `scrapling[all]`; browsers via `scrapling install` | D4Vinci/Scrapling (BSD-3-Clause) |
| [`agent-reach`](agent-reach/NOTES.md) | Read-only research across X, Reddit, YouTube transcripts, GitHub, job sites and Chinese platforms through one CLI; never signs in for you | `agent-reach` CLI (install from GitHub, not PyPI) | Panniantong/Agent-Reach (MIT) |
| [`aeo`](aeo/NOTES.md) | Answer-engine optimisation: measure and improve how ChatGPT, AI Overviews, Perplexity, Claude and others mention a brand, with labelled numbers and rates over many runs | An Elmo instance for measurement (or manual sampling) | elmohq/elmo (MIT) |
| [`treg-skills`](treg-skills/NOTES.md) | Six skills over the treg pay-per-call gateway: `treg` (search ~4,400 tools by the job, compare providers, call with spend caps), `web-access` (fallback for data your own tools can't reach), `rea-seo` (a competitor's search and AI-answer playbook), `rea-marketing` (holiday campaign teardown), `review-analysis` (reviews across 16 platforms), `jev-memory` (Claude Code memory mod) | treg account and balance; treg MCP or CLI | superdesigndev/treg (Apache-2.0 + Additional Terms) |

## Writing and content

Drafting in a house voice, editing, LinkedIn and social posts, articles, scripts.

| Skill | Does | Needs | Source |
|---|---|---|---|
| [`prompt-factory`](prompt-factory/NOTES.md) | Writes one long, reusable prompt for a role and task (69 role presets in 15 domains; XML, Claude, ChatGPT or Gemini format) after 5–7 questions, with a quality check and token count; for Projects, GPTs, Gems and agent system prompts. Presets date from Nov 2025 | Nothing; Python 3.8+ for the optional scripts | alirezarezvani/claude-code-skill-factory (MIT) |

## Code and engineering

Code review, debugging, testing, refactoring, architecture, deployment.

| Skill | Does | Needs | Source |
|---|---|---|---|
| [`pipecat-pr-skills`](pipecat-pr-skills/NOTES.md) | Pack of 3 for any git repo: regroup a messy branch into logical commits, check comments describe the code not the change, write a PR description for a reviewer coming in cold | git; `gh` for PR descriptions | pipecat-ai/pipecat (BSD-2-Clause) |
| [`security-audit`](security-audit/NOTES.md) | Defensive security review of code: guidance, diff review in a session or CI, multi-agent full audits with a report, threat-model drafts | A harness with subagents; Node 18+, git | cloudflare/security-audit-skill (MIT) |
| [`rattle-skills`](rattle-skills/NOTES.md) | Pack of 2 from Anthropic's Rattle research preview: write, prove and speed up Rattle programs (Rust-like code with contracts proved down to the x86 executable), and write and fix AnTT proofs. Not maintained upstream; not for production | A clone of anthropics/rattle; x86-64 Linux with AVX2 (WSL2 on Windows), Bazelisk, 16–32 GiB memory | anthropics/rattle (Apache-2.0) |
| [`crabbox-skills`](crabbox-skills/NOTES.md) | Pack of 2: run a repo's tests and builds on a separate box (local container, VM or cloud, any OS) with Crabbox, starting with a free local quickstart | `crabbox` CLI, Docker or Podman | openclaw/crabbox (MIT) |
| [`nano-coding`](nano-coding/NOTES.md) | One page of rules for writing less code the first time: build only what was asked, reuse before writing, flat files, one check, stop. Best for small tools; install per project | Nothing | NVlabs/nanolize (Apache-2.0) |

## Data, documents and files

Spreadsheets, PDFs, Word and PowerPoint files, data cleaning and analysis.

| Skill | Does | Needs | Source |
|---|---|---|---|
| [`docling`](docling/NOTES.md) | Convert PDFs (including scanned), Office files, HTML, images and audio to Markdown or JSON; extraction, chunking for RAG | `pip install docling` | docling-project/docling (MIT) |

## Automation and orchestration

Multi-step workflows, scheduled jobs, browser and computer use, delegating to subagents.

| Skill | Does | Needs | Source |
|---|---|---|---|
| [`difyctl`](difyctl/NOTES.md) | Operate a Dify server through difyctl or Dify's MCP tools: find and run operations, and build, test and publish Workflow and Chatflow apps through a spec → plan → build → hand-over flow with human gates | A Dify server; difyctl or the Dify MCP endpoint | langgenius/dify (modified Apache-2.0) |
| [`browser-use-skills`](browser-use-skills/NOTES.md) | Pack of 5: drive a real browser from Python helpers (local Chrome or cloud), the browser-use library reference, cloud API reference, isolated remote browsers, and 1–5 QA scoring of a site | `browser-use` CLI 1.x; Browser Use Cloud for `qa`, `cloud`, `remote-browser` | browser-use/browser-use (MIT) |
| [`openclaw-skills`](openclaw-skills/NOTES.md) | Pack of 20 from OpenClaw, each teaching one CLI: MCP from the shell (mcporter), tmux, summarise media, second-model review (oracle), spikes, diagrams, Python and Node debuggers, PDF edits, Whisper, ElevenLabs TTS, Gemini, Google Workspace, mail, Notion, Obsidian, Trello, X, feeds | the CLI each one names | openclaw/openclaw (MIT) |
| [`peekaboo`](peekaboo/NOTES.md) | See and drive macOS apps: screenshots, Accessibility maps, background clicks and typing pinned to a window; also an MCP server | macOS 15+, `peekaboo` | openclaw/Peekaboo (MIT) |

## Evals, review and QA

Testing skills and prompts, trigger evals, output rubrics, critic passes, verification loops.

| Skill | Does | Needs | Source |
|---|---|---|---|
| *(none yet)* | | | |

## Publishing and selling skills

Packaging, listing and maintaining skills on marketplaces (Agensi, PromptBase and others).

| Skill | Does | Needs | Source |
|---|---|---|---|
| *(none yet)* | | | |

## Installing a skill

Claude Code loads skills from `~/.claude/skills/<name>/` (all projects) or `<project>/.claude/skills/<name>/` (one project).

**Windows.** Copy the folder:

```powershell
Copy-Item -Recurse "<path-to>\agentic-tools-and-skills\skills\<name>" "$env:USERPROFILE\.claude\skills\<name>"
```

**macOS / Linux / WSL.** A symlink keeps it in step with this repo:

```bash
ln -s "$PWD/skills/<name>" ~/.claude/skills/<name>
```

Then start Claude Code and describe the job; the skill loads from its description, or call it by name (`/<name>`).

**Claude apps (web, desktop, mobile).** Zip the skill folder so `SKILL.md` sits at the top level or inside one folder, then upload it as a skill in the app's settings. Skills that run scripts need code execution turned on.

**Packs.** Where a folder holds several skills (one subfolder each), install only the subfolders you need; its `NOTES.md` says which.

Upstream repos that publish a Claude Code plugin can also be installed from GitHub with `/plugin`; each `NOTES.md` gives the command.
