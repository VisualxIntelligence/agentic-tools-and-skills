# treg — notes

**Source:** [superdesigndev/treg](https://github.com/superdesigndev/treg) @ `3e9d080` (16 December 2026), `treg` skill 0.33.0. Apache-2.0 with Additional Terms (no hosted, managed or embedded service for third parties without written permission), © 2026 Superdesign Dev Pty Ltd. Read 16 December 2026. **Nothing copied:** install the CLI from treg.to, add the MCP server, or add the Claude Code plugin. The skills are in [`../../skills/treg-skills/`](../../skills/treg-skills/NOTES.md).

## What it does

A gateway for agent tools, described upstream as "OpenRouter for agent tools". One token and one MCP server reach a curated catalog of about 4,400 endpoints from 150+ providers, each priced per call. treg relays each request and adds the provider's credential on its own server, so the agent never sees a key. A team can also register its own API keys, OAuth connections, CLIs and skills, and teammates' agents use them without the secrets leaving the server.

- **Catalog areas:** SEO and SERP (Semrush, Serpstat, SpyFu, DataForSEO, SerpApi, SE Ranking, Moz, Majestic), AI visibility, social and trends (X, TikTok, Instagram, YouTube, Reddit, LinkedIn via ScrapeCreators, TikHub and others), people and company enrichment (Hunter, Lusha, PDL, Apollo, Crunchbase, Diffbot), ad libraries and ad accounts (Meta, Google, Microsoft, TikTok, Pinterest, Snapchat), web search and extraction (Exa, Tavily, Firecrawl, Bright Data, Parallel), reviews, finance data, and image/video/voice/music models (the media side is mapped in motion-tools-and-skills `tools/treg`).
- **MCP tools** (`https://treg.to/mcp/`): `catalog_search`, `catalog_get`, `catalog_request`, `call`, `call_media`, `call_result`, `balance`, `my_tools`, `resources_list`, `feedback`, `review`, `mark`. **`call` spends money.** A second surface, `https://treg.to/mcp/v2/`, is the claude.ai connector: curated, read and write tools separated, and **no image, video or audio generation**.
- **Choosing a provider:** `catalog get <id>` compares providers of one job on price, share of calls answered, how often it found something, median time and days since last success.
- **Routed tools:** `treg.web.extract`, `treg.web.search`, `treg.google.serp.*`, `treg.people.email.find/verify` try the team's own key first, then the cheapest provider per hit, and move on when one misses.
- **Spend controls:** price shown before the call; `X-Treg-Route-Max-Cost` refuses a call above a cap (routed tools default to $1); answers from treg's archive cost 10%; `daily_free` tools take a `:free` suffix; `X-Treg-Cost-Micro` reports the charge. treg states 0% markup on provider prices.

## When to use it

- One wallet instead of a dozen subscriptions for occasional research and data calls.
- A team key vault: register the team's keys once, so agents (and contractors' agents) call the tools without holding the keys.
- **Not for** calls your own tools or connectors already make for free. **Not for** bulk loops without a cap: every hit is billed, repeats included.

## Setup

```bash
curl -fsSL https://treg.to/install.sh | sh     # CLI, plus the treg skill for each agent it finds
treg login                                      # browser; or --email you@x.com; or --token <team-token> for CI
treg catalog search "domain backlink summary"
```

- **Claude Code plugin:** `/plugin marketplace add superdesigndev/treg`, then `/plugin install treg@treg`; sign in through `/mcp`.
- **MCP only:** add `https://treg.to/mcp/` (or the connector URL `https://treg.to/mcp/v2/` in claude.ai) and sign in when asked.
- **Other agents:** `npx skills add superdesigndev/treg [--skill <name>]`, or `treg skill bootstrap`.
- **Self-host:** `pip install "tools-registry[server]"`, or `scripts/dev-local.sh up` in a clone (port 18790). Settings use the `TREG_` prefix (database, Fernet secret key, GitHub/Google sign-in, WorkOS SSO). Back up the Fernet key with the database. Running it for your own team is allowed; running it as a service for others needs permission.
- **Auth:** one treg token (`trg_live_…`), revocable in one place. Provider keys stay on treg's server.
- **Data:** every query and answer passes through treg (archived for its 10% repeat price; `Cache-Control: no-cache` forces a live call).

## Limits

- Most catalog entries upstream show a provider's own subscription price for reference; check the per-call price with `catalog get` before trusting a figure.
- Some sources are rate-limited, partner-only or have no official API (marked as such in the catalog).
- A routed miss can still be billed.

**Not tested here.** No account was created and nothing was called. Sources: the repo at `3e9d080`, its `README.md`, `USAGE.md` and `skills/treg/SKILL.md`, and treg.to (16 December 2026).
