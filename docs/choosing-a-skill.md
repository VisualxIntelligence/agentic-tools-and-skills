# Choosing a skill

The repo will collect skills that do similar jobs on purpose: each is kept for a strength the others lack. **Installing them all at once is the mistake.** The agent picks a skill by its description, and when several descriptions claim the same job, which one runs is unpredictable. This page names one default per job, says when to use the others instead, and suggests a starter set to keep installed.

Update it whenever a skill is added that overlaps with one already here. Also check new skills against those already installed on the account, so no two share a name.

## One default per job

| Job | Default | Use instead when… |
|---|---|---|
| **Scrape, crawl or extract data from a website** | [`scrapling-official`](../skills/scrapling-official/NOTES.md) | you are signed in to the site as yourself and need to click through it → a browser tool (Claude in Chrome, the built-in browser); the site has an API or export → use that; the page blocks every free route, or you need structured data from a platform you have no tool for → [`treg-skills/web-access`](../skills/treg-skills/NOTES.md) (paid per call) |
| **Read X, Reddit, YouTube transcripts or Chinese platforms** | [`agent-reach`](../skills/agent-reach/NOTES.md) | public pages a plain fetch can read → your own fetch tool |
| **Drive a browser from Claude Code** (forms, testing, JavaScript pages) | [`browser-use-skills/browser-use`](../skills/browser-use-skills/NOTES.md) | you are in the Claude desktop app or Chrome → their built-in browsers; bulk extraction → `scrapling-official` |
| **Test or record a web page you are building** (click-through, console, faked network, phone size, walkthrough video) | [`tools/playwright-cli`](../tools/playwright-cli/NOTES.md) with its own `playwright-cli` skill | open-ended work on other sites → `browser-use`; a score with evidence → `browser-use-skills/qa` |
| **QA-score a website or app** | [`browser-use-skills/qa`](../skills/browser-use-skills/NOTES.md) (Browser Use Cloud) | design critique rather than function → the [Impeccable](../plugins/impeccable/NOTES.md) plugin or the account's `design-audit` |
| **Keep new code small** (scripts, small tools) | [`nano-coding`](../skills/nano-coding/NOTES.md), per project | the account's `tdd-workflow` or `coding-standards` when tests and structure matter more: don't install them together; an existing repo that is too big → the [nanolize](../plugins/nanolize/NOTES.md) plugin; a film made in code → `nano-code2video` in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills/tree/main/skills/nano-code2video) |
| **Security review of code** | [`security-audit`](../skills/security-audit/NOTES.md) | the account's `security-review` covers web-app checklists; use `security-audit` for audits and diff reviews with evidence |
| **Read or convert documents** (scanned PDFs, Office files, batches) | [`docling`](../skills/docling/NOTES.md) | a single ordinary PDF → the Claude app's own reading or the `pdf-reading` skill |
| **Visibility in AI answers (AEO/GEO)** | [`aeo`](../skills/aeo/NOTES.md) | classic keyword SEO → the [OpenSEO](../plugins/openseo/NOTES.md) plugin, whose two `ai-*` skills overlap with `aeo`; reading how a competitor wins search and AI answers, as a one-off report → [`treg-skills/rea-seo`](../skills/treg-skills/NOTES.md) (paid per call) |
| **Live data or a generative model you have no tool for** (keyword volume, backlinks, a TikTok profile, ad libraries, a work email), paid per call | [`treg-skills/treg`](../skills/treg-skills/NOTES.md) with the [treg gateway](../tools/treg/NOTES.md) | your own connector or a free tool already does it → that; X, Reddit or YouTube reading only → `agent-reach` (free) |
| **Customer reviews across app stores and review sites** | [`treg-skills/review-analysis`](../skills/treg-skills/NOTES.md) | — |
| **Build or run Dify workflow and chatflow apps** | [`difyctl`](../skills/difyctl/NOTES.md) | — |
| **Drive a native desktop app** (no API, no connector) | the Claude desktop app's computer use (Windows and macOS) | macOS, from Claude Code or another agent, or in the background without taking focus → [`peekaboo`](../skills/peekaboo/NOTES.md); by voice with a model you choose, or as an MCP server for another agent, on a Mac → [`tools/freefall`](../tools/freefall/NOTES.md) (0.3.0, unsigned; Windows client only a terminal preview) |
| **Write code with machine-checked proofs** (contracts, invariants, verified Rust-like code) | [`rattle-skills`](../skills/rattle-skills/NOTES.md) (`rattle`, with `antt` for proof syntax) | ordinary Rust or production code → normal Rust tooling and tests: Rattle is an unmaintained research preview |
| **Run tests or builds away from your machine** | [`crabbox-skills/crabbox-quickstart`](../skills/crabbox-skills/NOTES.md) (local container, free) | a cloud box or another OS → [`crabbox-skills/crabbox`](../skills/crabbox-skills/NOTES.md) |
| **Use an app from the shell** (Gmail, Notion, Trello, X, mail) | the app's MCP connector, if the account has one | no connector, or a script with no agent in the loop → the matching CLI skill in [`openclaw-skills`](../skills/openclaw-skills/NOTES.md), or call the MCP server directly with [`tools/mcporter`](../tools/mcporter/NOTES.md) |
| **Diagram a system or codebase** (architecture, sequence, dependency graph, DB schema), as HTML, SVG, PNG or MP4 | `seecode` in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills/tree/main/skills/seecode) (`scan <dir>` maps modules and imports with file:line evidence) | a quick static diagram in a reply → the Claude app's inline visuals; Excalidraw or SVG source → [`openclaw-skills/diagram-maker`](../skills/openclaw-skills/NOTES.md) |

## Starter set

The skills worth keeping installed in `~/.claude/skills/` at all times. Keep it short; install the rest per project.

| Skill | Why it stays installed |
|---|---|
| *(none yet)* | |

## Harmless overlaps

Skills that share a topic but not a trigger, so both can be installed.

- **`scrapling-official` with the [`scrapling-mcp`](../tools/scrapling-mcp/NOTES.md) server.** The skill carries the MCP guide in `references/mcp-server.md`, so the two work together.
- **`treg-skills/treg` with the [treg MCP server or CLI](../tools/treg/NOTES.md).** The skill is the manual for the gateway; install both. `web-access` and `scrapling-official` can sit together because `web-access` tells the agent to try its own tools first.
- **`difyctl` with the [Dify MCP endpoint](../tools/dify/NOTES.md).** The skill is written for both; with both present it prefers difyctl.
