# Skills

Agent skills: each folder is a complete skill (`SKILL.md` plus any `references/`, `scripts/`, `assets/` and `evals/`), either copied from its upstream repo with its licence or written here. Each has a `NOTES.md` with our summary: what it does, when to use it, what it needs, what was tested and what we changed.

> **Which to install?** Skills that do similar jobs make triggering unpredictable when installed together. See [`../docs/choosing-a-skill.md`](../docs/choosing-a-skill.md) for one default per job.

Adding one? See [`../CONTRIBUTING.md`](../CONTRIBUTING.md) and start from [`../docs/templates/SKILL.md`](../docs/templates/SKILL.md).

## Research and analysis

Web and document research, competitor and market briefs, source checking, summarising.

| Skill | Does | Needs | Source |
|---|---|---|---|
| [`scrapling-official`](scrapling-official/NOTES.md) | Scrape and crawl websites with Scrapling: HTTP with real browser fingerprints, a stealth browser that passes Cloudflare checks, adaptive parsing, concurrent spiders, prompt-injection cleaning, RAG feeding | Python 3.10+, `scrapling[all]`; browsers via `scrapling install` | D4Vinci/Scrapling (BSD-3-Clause) |

## Writing and content

Drafting in a house voice, editing, LinkedIn and social posts, articles, scripts.

| Skill | Does | Needs | Source |
|---|---|---|---|
| *(none yet)* | | | |

## Code and engineering

Code review, debugging, testing, refactoring, architecture, deployment.

| Skill | Does | Needs | Source |
|---|---|---|---|
| *(none yet)* | | | |

## Data, documents and files

Spreadsheets, PDFs, Word and PowerPoint files, data cleaning and analysis.

| Skill | Does | Needs | Source |
|---|---|---|---|
| *(none yet)* | | | |

## Automation and orchestration

Multi-step workflows, scheduled jobs, browser and computer use, delegating to subagents.

| Skill | Does | Needs | Source |
|---|---|---|---|
| [`difyctl`](difyctl/NOTES.md) | Operate a Dify server through difyctl or Dify's MCP tools: find and run operations, and build, test and publish Workflow and Chatflow apps through a spec → plan → build → hand-over flow with human gates | A Dify server; difyctl or the Dify MCP endpoint | langgenius/dify (modified Apache-2.0) |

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
