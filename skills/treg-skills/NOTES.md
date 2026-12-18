# treg-skills — notes

> **Licence caution.** Apache-2.0 **with Additional Terms** ([LICENSE](LICENSE)): you may use and change these files freely, including commercially inside your own organisation, but you may not use the software "to provide a hosted, managed, or embedded service to third parties" without written permission from Superdesign (dev@treg.to). Using the skills to do your own or a client's research is fine; selling a product or service built on them is not, without asking.

**Source:** [superdesigndev/treg](https://github.com/superdesigndev/treg) @ `3e9d080` (16 December 2026), `treg` skill version 0.33.0, the `skills/` folder. Apache-2.0 with Additional Terms, © 2026 Superdesign Dev Pty Ltd ([LICENSE](LICENSE)). No `NOTICE` file upstream. Copied 16 December 2026.

## What it does

Six skills that work through **treg**, a pay-per-call gateway to about 4,400 tools from 150+ providers (SEO, social, enrichment, scraping, ads, review data, image/video/voice/music models). One treg token reaches them all; treg adds each provider's credential on its server, so the agent never holds a key. See [`../../tools/treg/`](../../tools/treg/NOTES.md) for the gateway itself.

| Skill | Does |
|---|---|
| [`treg`](treg/SKILL.md) | The gateway skill. Search the catalog by the job ("subreddit posts", "email verification catch-all"), read the price, call. Compares providers on price, success rate over N calls, typical time and recency; routed `treg.<capability>` tools (web extract, web search, Google SERP, email find/verify) pick the cheapest provider and fall back on a miss. Money rules: call without asking up to $0.01, agree a total before generation or batch loops, cap one call with `X-Treg-Route-Max-Cost`; repeat questions cost 10% from the archive. Error table: whose error it is, and when not to retry on another provider. |
| [`web-access`](web-access/SKILL.md) | A fallback for web data the agent's own tools cannot get: pages its fetch cannot read, and structured data from X, LinkedIn, Reddit, TikTok, Instagram, YouTube, Xiaohongshu, Amazon, app stores, Google Maps and papers. Tells the agent to use its own search, fetch, browser and MCP tools first. |
| [`rea-seo`](rea-seo/SKILL.md) | Reverse-engineers a company's search presence: what brings it search traffic, why AI answers recommend it (AEO/GEO), and what to copy, as a two-part report. |
| [`rea-marketing`](rea-marketing/SKILL.md) | Teardown of a brand's holiday marketing (Black Friday, Christmas, Singles' Day…): what ran on each channel, when, at what estimated budget, and whether sales moved. |
| [`review-analysis`](review-analysis/SKILL.md) | Reads, groups and counts customer reviews across 16 platforms (App Store, Google Play, Trustpilot by default; Google Maps, Amazon, Tripadvisor, Yelp, Steam, Reddit, YouTube and others): which release broke something, unshipped feature requests across a category, quarterly competitor complaints. |
| [`jev-memory`](jev-memory/SKILL.md) | Installs a Claude Code mod: after each answered prompt a classifier (Jev, via treg) decides what to remember and saves lasting preferences to `.claude/jev-memory.md`. The mod itself lives upstream in `examples/claude-code-mods/jev-memory`; the skill installs it from there. |

## When to use it

- Research jobs that need data your own tools cannot reach (backlinks, keyword volume, a TikTok profile, review counts across stores), paid per call rather than by monthly subscription.
- Competitor work for Makeena or clients: `rea-seo`, `rea-marketing`, `review-analysis`.
- **Not for** ordinary web pages your fetch can read: use your own tools, or [`scrapling-official`](../scrapling-official/NOTES.md) for scraping. **Not for** read-only X/Reddit/YouTube reading where [`agent-reach`](../agent-reach/NOTES.md) is free.
- **Not for** classic keyword SEO audits of your own site: [OpenSEO](../../plugins/openseo/NOTES.md). For measuring AI-answer visibility over many runs, [`aeo`](../aeo/NOTES.md) is the default; `rea-seo` is for reading a competitor.

## Requirements

- A treg account (sign in with GitHub, Google or an emailed code at treg.to; a new verified account gets $1.00 of credit once) and a prepaid balance. Calls through your own provider key, connected to treg, are not billed by treg.
- The treg MCP server or the `treg` CLI (see [`../../tools/treg/`](../../tools/treg/NOTES.md)). `jev-memory` needs the CLI and Claude Code 2.1.287 or later.
- `rea-*` and `review-analysis` spend money per run; `rea-seo` and `rea-marketing` list rough costs per step (cents to tens of cents). Agree a cap first.
- Data leaves the machine: every query goes to treg and on to the provider.

## Using it

Install one skill (see [`../README.md`](../README.md#installing-a-skill)), or from upstream: `npx skills add superdesigndev/treg --skill rea-seo`. Then, for example: "Reverse-engineer how Canva gets its search traffic and why ChatGPT recommends it."

**Not tested here.** Files copied and read; no treg account was used and nothing was called.

## Changes from upstream

- **Copied.** `skills/treg`, `web-access`, `rea-seo`, `rea-marketing`, `review-analysis`, `jev-memory` (one `SKILL.md` each), unchanged; the repo's `LICENSE`.
- **Left out.** `lead-signals` (in-market buyers from public signals), `recruit` (job post → ranked candidates with personal email and phone), `follower-analysis` (who a handle's followers are) and `examples/skills/job-hunt`: they compile personal data about private people; read them upstream if needed. `doomscroll`, `rea-growth`, `make-ugc` and `ai-ugc-video` went to [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) (`skills/treg-skills/`), where the video and content work is.
- **Added.** This `NOTES.md`.
