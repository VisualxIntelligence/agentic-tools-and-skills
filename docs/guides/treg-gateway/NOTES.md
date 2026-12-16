# treg gateway: recipes, plugin packaging and design notes

**Source:** [superdesigndev/treg](https://github.com/superdesigndev/treg) @ `3e9d080` (16 December 2026). Apache-2.0 with Additional Terms, © 2026 Superdesign Dev Pty Ltd. Read 16 December 2026. **Nothing copied:** this page points to the parts of the repo worth reading beyond the skills ([`skills/treg-skills`](../../../skills/treg-skills/NOTES.md)) and the gateway ([`tools/treg`](../../../tools/treg/NOTES.md)).

## Recipes: small chains of calls

`docs/hub-recipes/` and `examples/hub/` hold short, priced recipes that chain two or three catalog calls into one answer. Useful as patterns for our own research skills.

| Recipe | Does |
|---|---|
| `brand-mentions` | Who is talking about a brand this week on Reddit and X, with the loose keyword matches filtered out |
| `hn-mentions` | Hacker News stories and comments that mention a term (Algolia's free HN search) |
| `seo-domain-snapshot`, `domain-authority` | A domain's organic traffic, keywords, ads and backlinks in one call; Serpstat domain rank and backlink summary |
| `search-console-health` | One Search Console property's health, on your own connected Google account |
| `ai-visibility` | Ask ChatGPT, Gemini and Google AI Mode the same question and see who they mention |
| `company-consensus` | One company's details from two independent providers, and whether they agree |
| `engineering-team-size` | Engineer headcount from a domain: enrichment first, then the cheapest provider that answers |
| `email-list-hygiene`, `verified-email`, `lead-pipeline` | A free first pass over a lead list; one work email found and checked; a company's people with checked emails |
| `data-csv`, `data-sheets` | Serve the rows of an uploaded CSV or a public Google Sheet as a tool |

treg.to also publishes priced workflows (verified B2B lead list, Instagram creator screen, influencer finder, keyword volume and seasonality, competitor's live Meta ads, TikTok and Xiaohongshu category content) and three playbooks: GTM engineering, AI SEO, AI ads.

## Packaging one skill for many agent platforms

`plugins/` builds the same `treg` skill for Claude Code (`treg-claude`, with the MCP config), Copilot, Microsoft 365 Copilot, Antigravity, OpenClaw, ClawHub and MiniMax. Each target's rules are written down in `docs/CLAUDE-PLUGIN.md`, `docs/OPENCLAW-PLUGIN.md`, `docs/DSH-PLUGIN.md` and `docs/MINIMAX-PLUGIN.md`, and the machine-checkable ones are encoded in `scripts/` with tests. Points worth reusing:

- **Generate, don't hand-copy.** `scripts/build_plugin.py` builds every target from one source skill, so they never drift.
- **MiniMax** rejects any package that holds a credential and admits an authenticated MCP only through its App/Connector programme: ship skills-only there. Bump `version` on every content change; `exampleQueries` must be real.
- **skills.sh:** `skills.sh.json` groups the skills for `npx skills add`.

Read with [`../openclaw-ecosystem/`](../openclaw-ecosystem/NOTES.md) before publishing anything to ClawHub.

## Design notes for a credential-injecting tool proxy

`docs/context/architecture/` is a set of short design fragments, each naming the source files it describes. The ones that answer general questions about building an agent tool gateway:

- `proxy-model.md`: a faithful streaming relay (`proxy.py`'s `relay()`), with four auth shapes: `env`, `secret_file`, `oauth`, `cli_auth`.
- `auth-secrets.md`, `mcp-oauth.md`, `end-user-connections.md`: storing keys encrypted (Fernet), MCP sign-in by OAuth, and connecting a user's own Google or Meta account.
- `multi-tenancy.md`, `org-flow-control.md`, `org-endpoint-quota.md`: teams, rate limits and quotas per team.
- `money.md`, `route-rules.md`, `archive.md`, `replay.md`: prepaid balances, reserve-then-settle charging, routed fallback across providers, and a cache of answers.
- `media.md`: hosting reference files (images, audio, video) that a vendor's API must download, with capability URLs, a daily quota, expiry and SVG refused.

## Listing an API on treg

`docs/VENDORS.md` explains how a provider gets listed, and why each rule exists: self-serve keys, the key in a header, query or body (not the path), an endpoint that refuses a made-up key, a public pricing page, and docs with parameter types. Every listing is tested live. Relevant if Makeena ever offers an API of its own.
