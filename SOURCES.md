# Sources

The repositories surveyed for this collection, what was taken from each, and under which licence. Every copied folder carries its upstream `LICENSE` file and a `NOTES.md` naming the source commit.

Surveys so far: 13 December 2026 (1–2: Scrapling and Dify; 3–43: the 41 other repos named in "The GitHub Repo Offer Vault", summarised in [`docs/guides/open-source-apps-for-agents/`](docs/guides/open-source-apps-for-agents/NOTES.md)); 15 December 2026 (44–52: the OpenClaw ecosystem and MCP).

## How to add a row

- One row per repository per survey. A recheck of a repo already listed gets a new row that points back to the first (`(#3, rechecked)`).
- **Commit** is the short hash you copied or read from, so anyone can see exactly what was taken.
- **Licence** is what the repo's `LICENSE` file says, with the copyright holder. Write **None** in bold when there is no licence file: that repo is reference only.
- **In this repo** links to the folder's `NOTES.md`, or says *Reference only* with a link to its section in [`docs/reference-only.md`](docs/reference-only.md), or *Not copied* with the reason in a few words.
- Add the survey to "How the collection grew" in the [`README`](README.md) at the same time.

A blank row to copy is in [`docs/templates/SOURCES-row.md`](docs/templates/SOURCES-row.md).

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 1 | [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | Adaptive web-scraping framework: fetchers, stealth browser, parser, spiders, CLI, MCP server and an official agent skill | BSD-3-Clause (© Karim Shoair) | `d36a41d` | [`skills/scrapling-official/`](skills/scrapling-official/NOTES.md) (the agent skill, folder renamed); [`tools/scrapling-mcp/`](tools/scrapling-mcp/NOTES.md) (notes only); prompt-injection rule in [`docs/techniques.md`](docs/techniques.md#11-rules-learnt-from-surveys). Not copied: the packaged `.zip` (same files), the docs site (covered by the skill's `references/`) |
| 2 | [langgenius/dify](https://github.com/langgenius/dify) | Self-hostable LLM app platform: workflows, RAG, agents, plugins; MCP endpoint and difyctl CLI | Modified Apache-2.0 (© LangGenius, Inc.; no multi-tenant service without a licence, keep the console logo) | `1d0521d` | [`skills/difyctl/`](skills/difyctl/NOTES.md); [`tools/dify/`](tools/dify/NOTES.md) (notes only); skill-tree and description rules in [`docs/techniques.md`](docs/techniques.md#11-rules-learnt-from-surveys). Not copied: six internal dev skills in `.agents/skills/` (scoped to Dify's own codebase), `dify-agent`, `connectors/` |
| 3 | [every-app/open-seo](https://github.com/every-app/open-seo) | Semrush/Ahrefs alternative with MCP and an SEO plugin | MIT | `e00d5d6` | [`plugins/openseo/`](plugins/openseo/NOTES.md) (notes only) |
| 4 | [mutonby/openshorts](https://github.com/mutonby/openshorts) | Long video → 9:16 clips, MCP | MIT, except `cloud/` | `8779f2e` | Not copied: video, already in motion-tools-and-skills (`tools/openshorts`) |
| 5 | [presenton/presenton](https://github.com/presenton/presenton) | AI presentation generator with built-in MCP | Apache-2.0 | `2c23259` | Guide row only |
| 6 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | Local voice cloning, TTS and dubbing; MCP, skills | AGPL-3.0 | `a9855fc` | Guide row only; candidate for motion-tools-and-skills |
| 7 | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | Multi-agent security audit skill | MIT (© Cloudflare, Inc.) | `b76cf16` | [`skills/security-audit/`](skills/security-audit/NOTES.md) |
| 8 | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Role plugins marketplace | Apache-2.0 (© Anthropic) | `ac1fedc` | [`plugins/anthropic-knowledge-work-plugins/`](plugins/anthropic-knowledge-work-plugins/NOTES.md) (notes only) |
| 9 | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Read-only platform access CLI, skill and MCP | MIT (© Agent Eyes) | `3bf3f00` | [`skills/agent-reach/`](skills/agent-reach/NOTES.md) |
| 10 | [metabase/metabase](https://github.com/metabase/metabase) | BI dashboards with built-in MCP | AGPL-3.0 + commercial enterprise | `5e1e69a` | Guide row only |
| 11 | [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | Document archive with OCR | GPL-3.0 | `8afd3d5` | Guide row only (no agent material) |
| 12 | [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja) | Invoicing with built-in MCP | **Elastic-2.0** | `40a67c4` | Guide row only |
| 13 | [dubinc/dub](https://github.com/dubinc/dub) | Short links and attribution | AGPL-3.0 + commercial `ee` | `d491d09` | Guide row only |
| 14 | [knadh/listmonk](https://github.com/knadh/listmonk) | Newsletters with built-in MCP | AGPL-3.0 | `185b0a6` | Guide row only |
| 15 | [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) | Social scheduling with MCP and CLI | AGPL-3.0 | `3319799` | Guide row only |
| 16 | [m-bain/whisperX](https://github.com/m-bain/whisperX) | Word-level transcription | BSD-2-Clause | `8d8e43b` | Not copied: already in motion-tools-and-skills (`tools/whisperx`) |
| 17 | [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | Real-time voice agent framework | BSD-2-Clause | `86d7841` | [`skills/pipecat-pr-skills/`](skills/pipecat-pr-skills/NOTES.md) (3 of 12 contributor skills that work in any repo) |
| 18 | [docling-project/docling](https://github.com/docling-project/docling) | Document conversion, skill, MCP | MIT (© The Docling Contributors) | `8020a63` | [`skills/docling/`](skills/docling/NOTES.md) |
| 19 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Image and video generation nodes | GPL-3.0 | `6fe8a34` | Not copied: already in motion-tools-and-skills |
| 20 | [browser-use/browser-use](https://github.com/browser-use/browser-use) | Browser control for agents: skills, MCP, CLI | MIT (© Gregor Zunic) | `b9e1469` | [`skills/browser-use-skills/`](skills/browser-use-skills/NOTES.md) (5 of 6 skills; `x402` left out) |
| 21 | [anthropics/financial-services](https://github.com/anthropics/financial-services) | Finance plugins and agents marketplace | Apache-2.0 (© Anthropic) | `18162e3` | [`plugins/anthropic-financial-services/`](plugins/anthropic-financial-services/NOTES.md) (notes only) |
| 22 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | Web → Markdown service, MCP, skills | AGPL-3.0 | `30db9e2` | [`tools/firecrawl/`](tools/firecrawl/NOTES.md) (notes only) |
| 23 | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | Omnichannel support inbox | MIT + commercial `enterprise/` | `f2f360b` | Guide row only |
| 24 | [twentyhq/twenty](https://github.com/twentyhq/twenty) | Open CRM with MCP and agent skills | AGPL-3.0 + some commercial files | `42abf1a` | Guide row only (agent skills are AGPL and for building Twenty apps) |
| 25 | [activepieces/activepieces](https://github.com/activepieces/activepieces) | Workflow automation with built-in MCP | MIT + commercial `ee` | `d04eb57` | [`tools/activepieces/`](tools/activepieces/NOTES.md) (notes only). Not copied: its `.agents/skills/` are mostly other projects' skills (Vercel's agent-browser, Mintlify, evlog, Anthropic's mcp-builder), whose licences are their authors' |
| 26 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML → video, skills and plugin | Apache-2.0 | `bd4bcc4` | Not copied: already in motion-tools-and-skills |
| 27 | [formbricks/formbricks](https://github.com/formbricks/formbricks) | Surveys | AGPL-3.0 + commercial `ee`; some packages MIT | `e262c28` | Guide row only |
| 28 | [documenso/documenso](https://github.com/documenso/documenso) | E-signatures | AGPL-3.0 | `d95266f` | Guide row only |
| 29 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design review plugin for coding agents | Apache-2.0 | `6a5c946` | [`plugins/impeccable/`](plugins/impeccable/NOTES.md) (notes only) |
| 30 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Agentic video production | AGPL-3.0 | `816c0f8` | Guide row only; candidate for motion-tools-and-skills |
| 31 | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | AI tutor with plugin and MCP store | Apache-2.0 | `1961fbe` | [`plugins/deeptutor/`](plugins/deeptutor/NOTES.md) (copied) |
| 32 | [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) | Bot team with a VM; stdio MCP | Apache-2.0 | `c02f615` | Guide row only (its skills are app-specific) |
| 33 | [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | CAD plugin with 9 skills and MCP | MIT | `644b13f` | [`plugins/text-to-cad/`](plugins/text-to-cad/NOTES.md) (notes only) |
| 34 | [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) | NotebookLM alternative with MCP | MIT | `214788a` | Guide row only |
| 35 | [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io) | Page change monitoring with built-in MCP | Apache-2.0 | `daaacc4` | [`tools/changedetection-io/`](tools/changedetection-io/NOTES.md) (notes only) |
| 36 | [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma) | Uptime monitoring | MIT | `428b508` | Guide row only |
| 37 | [ActivityWatch/activitywatch](https://github.com/ActivityWatch/activitywatch) | Local time tracking | MPL-2.0 | `30b0686` | Guide row only (no agent material) |
| 38 | [elmohq/elmo](https://github.com/elmohq/elmo) | AEO/GEO visibility tracking, skill, MCP | MIT (© Blue Whale Software, LLC) | `6a17993` | [`skills/aeo/`](skills/aeo/NOTES.md) |
| 39 | [blakeblackshear/frigate](https://github.com/blakeblackshear/frigate) | Camera recorder with object detection | MIT | `b466fed` | Guide row only (no agent material) |
| 40 | [inventree/InvenTree](https://github.com/inventree/InvenTree) | Inventory management | MIT | `d3b7dc9` | Guide row only (no agent material) |
| 41 | [baptisteArno/typebot.io](https://github.com/baptisteArno/typebot.io) | Chatbot builder | **FSL-1.1** (Apache-2.0 after 2 years) | `545b2df` | Guide row only |
| 42 | [traccar/traccar](https://github.com/traccar/traccar) | GPS fleet tracking | Apache-2.0 | `5b477ef` | Guide row only |
| 43 | [frappe/hrms](https://github.com/frappe/hrms) | HR and payroll | GPL-3.0 | `557e5b1` | Guide row only (no agent material) |
| — | D4Vinci/Scrapling, langgenius/dify | Also in the vault | | | Already surveyed as #1 and #2 |

Not copied from any repo above: internal dev skills kept in `.claude/skills/` or `.agents/skills/` (they work only on that repo's own code), and contributor-only plugin marketplaces (Pipecat's `pipecat-dev`).

### 15 December 2026: OpenClaw ecosystem and MCP (44–52)

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 44 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | Personal AI assistant on your own machine, reached through chat apps; Gateway, memory, schedules, skills, plugins, MCP | MIT (© 2026 OpenClaw Foundation) | `46f53bb` (2026.12.11) | 20 of 52 bundled skills copied: [`skills/openclaw-skills/`](skills/openclaw-skills/NOTES.md); notes: [`starters/openclaw/`](starters/openclaw/NOTES.md) |
| 45 | [openclaw/clawhub](https://github.com/openclaw/clawhub) | Public registry and CLI for OpenClaw skills, plugins and templates | MIT (© 2026 Peter Steinberger) | `b8f9bd6` | Not copied (a web service); [`docs/guides/openclaw-ecosystem/`](docs/guides/openclaw-ecosystem/NOTES.md) |
| 46 | [openclaw/openclaw-enterprise](https://github.com/openclaw/openclaw-enterprise) | Kubernetes control plane for agent workloads | MIT (© 2026 OpenAI) | `11a3661` | Not copied (infrastructure, no portable skills); [`docs/guides/openclaw-ecosystem/`](docs/guides/openclaw-ecosystem/NOTES.md) |
| 47 | [openclaw/clawrouter](https://github.com/openclaw/clawrouter) | API gateway and model router with scoped keys, budgets, retention and metering | MIT (© 2026 openclaw) | `a09c6e1` | Not copied (a service); [`docs/guides/openclaw-ecosystem/`](docs/guides/openclaw-ecosystem/NOTES.md) |
| 48 | [openclaw/crabbox](https://github.com/openclaw/crabbox) | Local, VM or cloud boxes for agents' tests and builds | MIT (© 2026 openclaw) | `d9744dd` (0.81) | Two skills copied: [`skills/crabbox-skills/`](skills/crabbox-skills/NOTES.md) |
| 49 | [openclaw/Peekaboo](https://github.com/openclaw/Peekaboo) | macOS screen capture and UI automation, CLI and MCP server | MIT (© 2025 Peter Steinberger) | `6708073` (4.9.12) | Skill copied: [`skills/peekaboo/`](skills/peekaboo/NOTES.md) |
| 50 | [openclaw/mcporter](https://github.com/openclaw/mcporter) | MCP servers from the shell or TypeScript; CLI and typed-client generator | MIT (© 2026 Peter Steinberger) | `8d15349` (0.18.0) | Notes: [`tools/mcporter/`](tools/mcporter/NOTES.md) |
| 51 | [VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | Filtered index of about 5,300 ClawHub skills | MIT (© 2026 VoltAgent) | `215bd79` | Links only, nothing to copy; [`docs/guides/openclaw-ecosystem/`](docs/guides/openclaw-ecosystem/NOTES.md) |
| 52 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | The seven MCP reference servers | MIT → Apache-2.0 (transition) | `172e0d5` | Notes: [`tools/mcp-reference-servers/`](tools/mcp-reference-servers/NOTES.md) |

The same list named three sites, not repositories: openclaw.ai (install lines in the starter notes), ollama.com (Ollama set-up in the starter notes) and modelcontextprotocol.io (summarised in the guide). Internal contributor skills in each repo's `.agents/skills/` were not copied.

### 16 December 2026: treg (53)

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 53 | [superdesigndev/treg](https://github.com/superdesigndev/treg) | "OpenRouter for agent tools": one token and MCP server for about 4,400 pay-per-call tools from 150+ providers, keys added server-side; CLI, Claude Code plugin, 13 workflow skills, self-hostable registry | Apache-2.0 + Additional Terms (no hosted, managed or embedded service for third parties without permission), © 2026 Superdesign Dev Pty Ltd | `3e9d080` (skill 0.33.0) | Six skills copied: [`skills/treg-skills/`](skills/treg-skills/NOTES.md); notes: [`tools/treg/`](tools/treg/NOTES.md); guide: [`docs/guides/treg-gateway/`](docs/guides/treg-gateway/NOTES.md). `doomscroll`, `rea-growth`, `make-ugc` and `ai-ugc-video` copied to motion-tools-and-skills instead |

Left out: `lead-signals`, `recruit`, `follower-analysis` and `examples/skills/job-hunt` (they compile personal data about private people), and treg's own contributor skills in `.claude/` and `.agents/`. The site treg.to (catalog, workflows, playbooks, `llms.txt`) was read for the notes.

### 18 December 2026: claude-code-skill-factory (54)

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 54 | [alirezarezvani/claude-code-skill-factory](https://github.com/alirezarezvani/claude-code-skill-factory) | Generators for skills, agents, prompts, hooks and slash commands, with 14 generated skills, 5 guide agents and 17 commands | MIT (© 2025 Reza Rezvani) | `ba18b31` (12 Nov 2025) | One skill copied: [`skills/prompt-factory/`](skills/prompt-factory/NOTES.md) |

Reviewed, not copied:

- **`hook-factory`.** Its templates and generator write hooks that Claude Code does not run as intended: `matcher` as an object (`{"tool_names": [...]}`) where Claude Code expects a string pattern (`"Write|Edit"`), the file path read from `$CLAUDE_TOOL_FILE_PATH` where Claude Code sends the tool input as JSON on stdin, and a `PrePush` event that does not exist (checked against the Claude Code hooks reference, 18 December 2026). Its validator's checks (destructive commands, secrets in commands, tool detection, silent failure, timeouts) are a sound list for reviewing any hook.
- **`agent-factory`, `slash-command-factory`, `claude-md-enhancer`, the five guide agents and the commands.** They overlap with the account's `skill-creator` and with Claude Code's own `/agents` and plugin tooling, and slash commands are now written as skills.
- **`codex-cli-bridge`.** CLAUDE.md → AGENTS.md sync; this repo already keeps both files by hand.
- **Out of scope:** `aws-solution-architect`, `ms365-tenant-manager`, `app-store-optimization`, `scrum-master-agent`, `tdd-guide`, `tech-stack-evaluator`, `social-media-analyzer` (70 lines of generic metrics) and `content-trend-researcher` (its "analysis" of Google Trends, Reddit, LinkedIn and others is simulated, not fetched; use [`treg-skills`](skills/treg-skills/NOTES.md) or [`agent-reach`](skills/agent-reach/NOTES.md) for live data).

The same list's other links were motion material and went to [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) (its rows 204–209): Teardown, SeeCode and Factory copied, tinycharts reference only (PolyForm Noncommercial), Anatomy rechecked. SeeCode's `scan` command also maps a codebase's modules and imports into a diagram; it is listed in [`docs/choosing-a-skill.md`](docs/choosing-a-skill.md).

### 20 December 2026: Freefall and Bob (55–56)

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 55 | [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | A voice and screen agent: streamed one-command-per-line plans from any model, a fast decision model, a safety gate; Mac app, Windows and Linux terminal clients in preview; MCP server | MIT (© Freefall contributors) | `67d3757` (0.3.0) | Notes only: [`tools/freefall/`](tools/freefall/NOTES.md) |
| 56 | [Bndrwe/bob](https://github.com/Bndrwe/bob) | A headless 3D modeller and path tracer for agents, with an MCP server | MIT (© Andrew) | `bce683c` | Motion material: copied to [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) `tools/bob/` (its row 210) |

### 20 December 2026: Rattle (57)

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 57 | [anthropics/rattle](https://github.com/anthropics/rattle) | Anthropic's research-preview, Rust-like, dependently typed language: function contracts proved in AnTT and carried down to the x86-64 executable by verified backends; also AnTT (proof checker), a formal x86 and Linux model, and demos (verified zlib, ray tracer, expression compiler). Not maintained, not security audited | Apache-2.0 (© 2026 Anthropic PBC) | `3237c14` (17 Dec 2026) | Two skills copied: [`skills/rattle-skills/`](skills/rattle-skills/NOTES.md) |

Left out: the language, compiler, AnTT, the x86 model and the examples (the skills point into a clone of the repository instead).

### 22 December 2026: Playwright and Anthropic's skills (58–59)

From a 20-repo "3D motion studio" list. The other eighteen are motion, 3D or web animation projects and are recorded in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) (its rows 212–219).

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 58 | [microsoft/playwright](https://github.com/microsoft/playwright) | Browser automation and testing; since 2026 also a command line and three skills for coding agents | Apache-2.0 (© Microsoft Corporation) | `3e38e4b`; npm `@playwright/cli` 0.1.27 | Notes only: [`tools/playwright-cli/`](tools/playwright-cli/NOTES.md) |
| 59 | [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's public skills: documents, design, `mcp-builder`, `skill-creator`, `webapp-testing` and others (19) | Apache-2.0 per skill folder; no licence file at the root | `c82f95b` (4 December 2026) | Reference only: [`docs/reference-only.md`](docs/reference-only.md#2-anthropics-public-skills--already-installed-or-covered) |

### 23 December 2026: nanolize (60)

From a list of eleven links shared with motion-tools-and-skills. The others are motion and video projects and are recorded in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) (its rows 220–231).

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 60 | [NVlabs/nanolize](https://github.com/NVlabs/nanolize) | NVIDIA's tools for smaller agent-written code: a plugin and CLI that rewrite a repo and verify the result, and two standalone skills | Apache-2.0 (© 2026 NVIDIA CORPORATION & AFFILIATES) | `b184db3` (1.1) | [`skills/nano-coding/`](skills/nano-coding/NOTES.md) copied; notes for the plugin in [`plugins/nanolize/`](plugins/nanolize/NOTES.md). `nano-code2video` is in the motion repo |

### 25 December 2026: an article on Opus 5.6 (61)

One X article, shared for both repos. It links to no repository. Its motion section is recorded in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) (its row 232).

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 61 | [seeco (@seeconvm) on X](https://x.com/seeconvm/status/2135124526451294633) | "Claude Opus 5.6: The Full Breakdown", 22 December 2026: an article, not a repository | No licence stated | — | Nothing copied. Our own guide, checked against Anthropic's documentation: [`docs/guides/claude-opus-5-6/`](docs/guides/claude-opus-5-6/NOTES.md) |

### 27 December 2026: a film-crew list (62–63)

From a list of twelve repositories shared with motion-tools-and-skills. All twelve are film and 3D projects and are recorded in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) (its rows 233–244). Two of them gave a rule each for this repo.

| # | Repository | What it is | Licence | Commit | In this repo |
|---|---|---|---|---|---|
| 62 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML-to-video renderer with a local preview server and agent skills | Apache-2.0 (© 2026 HeyGen, Inc.) | `d37b3e2` (0.10.77) | Not copied. The local-server rule in [`docs/techniques.md`](docs/techniques.md#11-rules-learnt-from-surveys) comes from its commit `39d059e7` |
| 63 | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | MCP server that drives an open Blender | GPL-3.0-or-later | `ed60f22` (2.7.0) | Not copied. The safe-mode rule in [`docs/techniques.md`](docs/techniques.md#11-rules-learnt-from-surveys), in our own words |
