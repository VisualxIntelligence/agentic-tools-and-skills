# Open-source apps an agent can drive — notes

**Source:** Our own writing (MIT). A survey of the 43 repositories named in "The GitHub Repo Offer Vault: 44 Paid Offers Built on Free Open-Source Repos" (a Notion page by AI Operator Academy, read 13 December 2026; browser-use appears in two offers). The page's offers, prices and lead lists are not copied; see [`../../reference-only.md`](../../reference-only.md). Each repo was read at the commit listed in [`../../../SOURCES.md`](../../../SOURCES.md) (survey 2).

## What this is

The vault's idea: a business pays for an outcome, not a repo, so a free open-source app plus Claude Code to set it up becomes a paid service. This guide checks each repo for what matters before doing that: **what it is, whether its licence lets you run it for clients, and how an agent connects to it** (MCP server, skill, plugin, API). It points to the items copied or noted in this repo and in motion-tools-and-skills.

**Licences decide the offer.** The "For client work" column is a plain-language reading, not legal advice. Check the licence text before selling a service built on any of these.

- **MIT, Apache-2.0, BSD, MPL-2.0:** run, modify and host for clients. Keep the licence and notices.
- **AGPL-3.0:** fine to run for a client. If you **modify** it and let people use it over a network, you must offer them your modified source.
- **GPL-3.0:** fine to run. Distributing modified copies means distributing source too.
- **Open core** (MIT or AGPL core plus an `ee/` folder): the core is free; enterprise features need a paid licence.
- **Elastic-2.0, FSL, Dify's modified Apache:** restrictions on offering the software itself as a service (details in the rows).

## The repos

| # | Repo | What it is | Licence | For client work | Agent entry points | Here |
|---|---|---|---|---|---|---|
| 1 | [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | Scraping framework, stealth browser, spiders | BSD-3-Clause | Yes; mind site terms | Skill, MCP (17 tools), CLI | [`skills/scrapling-official`](../../../skills/scrapling-official/NOTES.md), [`tools/scrapling-mcp`](../../../tools/scrapling-mcp/NOTES.md) |
| 2 | [langgenius/dify](https://github.com/langgenius/dify) | LLM app platform: workflows, RAG, agents | Modified Apache-2.0 | One workspace yes; multi-tenant needs a licence; keep the logo | MCP endpoint, difyctl skill and CLI | [`skills/difyctl`](../../../skills/difyctl/NOTES.md), [`tools/dify`](../../../tools/dify/NOTES.md) |
| 3 | [every-app/open-seo](https://github.com/every-app/open-seo) | Semrush/Ahrefs alternative | MIT | Yes (DataForSEO usage is paid) | Plugin (12 skills), MCP | [`plugins/openseo`](../../../plugins/openseo/NOTES.md) |
| 4 | [mutonby/openshorts](https://github.com/mutonby/openshorts) | Long video → captioned 9:16 clips | MIT, except `cloud/` | Yes (not `cloud/`) | MCP, API, skill and plugin | motion-tools-and-skills `tools/openshorts` |
| 5 | [presenton/presenton](https://github.com/presenton/presenton) | AI presentation generator and API | Apache-2.0 | Yes | Built-in MCP (Streamable HTTP), API | This guide |
| 6 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | Local voice cloning, TTS and dubbing | AGPL-3.0 | Yes; share modifications you serve | Local API, MCP, skills (`npx skills add debpalash/VoiceStudio`) | Candidate for motion-tools-and-skills |
| 7 | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | Multi-agent security audit of code | MIT | Yes | Skill | [`skills/security-audit`](../../../skills/security-audit/NOTES.md) |
| 8 | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Role plugins (sales, legal, finance…) | Apache-2.0 | Yes | Plugin marketplace | [`plugins/anthropic-knowledge-work-plugins`](../../../plugins/anthropic-knowledge-work-plugins/NOTES.md) |
| 9 | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Read-only access to X, Reddit, YouTube, Chinese platforms | MIT | Yes; mind platform terms | CLI, skill, MCP | [`skills/agent-reach`](../../../skills/agent-reach/NOTES.md) |
| 10 | [metabase/metabase](https://github.com/metabase/metabase) | BI dashboards | AGPL-3.0 + commercial enterprise | Yes (core) | Built-in MCP on every plan (`/api/metabase-mcp`); MCP skills in `resources/mcp/v2/skills` | This guide |
| 11 | [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | Document archive with OCR | GPL-3.0 | Yes | REST API | This guide |
| 12 | [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja) | Invoicing, quotes, payments | **Elastic-2.0** | **Not as a hosted or managed service for others**; set it up in the client's own account | Built-in MCP (`MCP.md`), API | This guide |
| 13 | [dubinc/dub](https://github.com/dubinc/dub) | Short links, QR codes, attribution | AGPL-3.0 + commercial `ee` | Yes (core) | API (OpenAPI) | This guide |
| 14 | [knadh/listmonk](https://github.com/knadh/listmonk) | Newsletters and mailing lists | AGPL-3.0 | Yes | Built-in MCP (`docs/.../apis/mcp.md`), API | This guide |
| 15 | [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) | Social media scheduling | AGPL-3.0 | Yes | MCP, CLI, connectors (self-hosted too) | This guide |
| 16 | [m-bain/whisperX](https://github.com/m-bain/whisperX) | Word-level speech transcription | BSD-2-Clause | Yes | CLI, Python | motion-tools-and-skills `tools/whisperx` |
| 17 | [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | Framework for real-time voice agents | BSD-2-Clause | Yes | Python, CLI; user skills in the separate `pipecat-ai/skills` repo | [`skills/pipecat-pr-skills`](../../../skills/pipecat-pr-skills/NOTES.md) (3 contributor skills that work anywhere) |
| 18 | [docling-project/docling](https://github.com/docling-project/docling) | Document conversion to Markdown/JSON | MIT | Yes | Skill, MCP, CLI | [`skills/docling`](../../../skills/docling/NOTES.md) |
| 19 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Node-based image and video generation | GPL-3.0 | Yes; models have their own licences | Comfy MCP (local or cloud) | motion-tools-and-skills (ComfyUI notes) |
| 20 | [browser-use/browser-use](https://github.com/browser-use/browser-use) (two offers) | Browser control for agents, local or cloud | MIT | Yes (cloud usage is paid) | Skills, MCP, CLI | [`skills/browser-use-skills`](../../../skills/browser-use-skills/NOTES.md) |
| 21 | [anthropics/financial-services](https://github.com/anthropics/financial-services) | Finance plugins and agents | Apache-2.0 | Yes; outputs need qualified review | Plugin marketplace | [`plugins/anthropic-financial-services`](../../../plugins/anthropic-financial-services/NOTES.md) |
| 22 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | Web → Markdown for agents | AGPL-3.0 | Yes; cloud API unaffected | CLI, MCP, skills, API | [`tools/firecrawl`](../../../tools/firecrawl/NOTES.md) |
| 23 | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | Omnichannel support inbox | MIT + commercial `enterprise/` | Yes (core) | API; its AI assistant (Captain) connects to MCP servers | This guide |
| 24 | [twentyhq/twenty](https://github.com/twentyhq/twenty) | Open CRM | AGPL-3.0 + some commercial files | Yes (core) | MCP; agent skills for building Twenty apps (AGPL; `npx skills add`) | This guide |
| 25 | [activepieces/activepieces](https://github.com/activepieces/activepieces) | Workflow automation, 280+ apps | MIT + commercial `ee` | Yes (core) | Built-in MCP; pieces as MCP tools | [`tools/activepieces`](../../../tools/activepieces/NOTES.md) |
| 26 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML → deterministic video | Apache-2.0 | Yes | Skills, plugin, CLI | motion-tools-and-skills `tools/hyperframes-skills` |
| 27 | [formbricks/formbricks](https://github.com/formbricks/formbricks) | Surveys | AGPL-3.0 + commercial `ee`; some packages MIT | Yes (core) | API; MCP access in code | This guide |
| 28 | [documenso/documenso](https://github.com/documenso/documenso) | E-signatures | AGPL-3.0 | Yes | API | This guide |
| 29 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design review for coding agents | Apache-2.0 | Yes | Plugin (skill, 5 subagents, hooks) | [`plugins/impeccable`](../../../plugins/impeccable/NOTES.md) |
| 30 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Agentic video production, 12 pipelines | AGPL-3.0 | Yes; share modifications you serve | 141 skill files for coding agents | Candidate for motion-tools-and-skills |
| 31 | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | Personal AI tutor on course material | Apache-2.0 | Yes | Plugin (3 skills), MCP services store, CLI | [`plugins/deeptutor`](../../../plugins/deeptutor/NOTES.md) |
| 32 | [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) | Bot team with a virtual machine | Apache-2.0 | Yes | stdio MCP server; 12 skills specific to the app | This guide |
| 33 | [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | Design physical parts with AI | MIT | Yes | Plugin (9 skills), MCP | [`plugins/text-to-cad`](../../../plugins/text-to-cad/NOTES.md) |
| 34 | [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) | NotebookLM alternative (sources, chat, podcasts) | MIT | Yes | MCP server, API | This guide |
| 35 | [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io) | Page change monitoring | Apache-2.0 | Yes | Built-in MCP (30 tools) | [`tools/changedetection-io`](../../../tools/changedetection-io/NOTES.md) |
| 36 | [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma) | Uptime monitoring | MIT | Yes | MCP router in code, API | This guide |
| 37 | [ActivityWatch/activitywatch](https://github.com/ActivityWatch/activitywatch) | Local time tracking | MPL-2.0 | Yes; collects personal activity data, so get consent | Local REST API | This guide |
| 38 | [elmohq/elmo](https://github.com/elmohq/elmo) | AI-answer (AEO/GEO) visibility tracking | MIT | Yes | Skill, MCP, API | [`skills/aeo`](../../../skills/aeo/NOTES.md) |
| 39 | [blakeblackshear/frigate](https://github.com/blakeblackshear/frigate) | Camera recorder with local object detection | MIT | Yes; camera footage is personal data | API, MQTT | This guide |
| 40 | [inventree/InvenTree](https://github.com/inventree/InvenTree) | Inventory management | MIT | Yes | REST API | This guide |
| 41 | [baptisteArno/typebot.io](https://github.com/baptisteArno/typebot.io) | Chatbot builder | **FSL-1.1 (Apache-2.0 after 2 years)** | Use it for a client's chatbot; **not** to offer a competing chatbot-builder service | API | This guide |
| 42 | [traccar/traccar](https://github.com/traccar/traccar) | GPS fleet tracking | Apache-2.0 | Yes; location data is personal data | MCP in code, API | This guide |
| 43 | [frappe/hrms](https://github.com/frappe/hrms) | HR and payroll | GPL-3.0 | Yes | REST API (Frappe) | This guide |

## What this survey adds to the repo

- **Copied skills:** `security-audit`, `browser-use-skills`, `aeo`, `docling`, `agent-reach` (with Scrapling and Dify from survey 1).
- **Plugin notes:** knowledge-work plugins, financial-services, Impeccable, text-to-cad, OpenSEO.
- **Tool notes:** Firecrawl, Activepieces, changedetection.io.
- **Business apps with built-in MCP servers** (Metabase, Invoice Ninja, Listmonk, Postiz, Presenton, Twenty, Open Notebook, Traccar, Uptime Kuma) stay in this table. Add one as its own `tools/` note when a project uses it.

## Patterns worth keeping

- **Apps now ship their own MCP servers.** More than half the repos in the table list one (see the "Agent entry points" column), often scoped to the signed-in user's permissions (Metabase, Activepieces, changedetection.io). Prefer the built-in server to a third-party wrapper.
- **Skills ship inside the app's repo** and install with `npx skills add <owner>/<repo>` or a `/plugin` marketplace. Many repos also keep internal dev skills in `.claude/skills` or `.agents/skills` that only work on their own code; those were not copied (see SOURCES).
- **Read-only first.** The better servers (Metabase, changedetection.io) separate read tools from write tools and let admins block the write tools. Start an agent on read-only access.

**Not tested here.** Every repo was read at its commit (tree, licence, README, agent files); no app was installed or run.
