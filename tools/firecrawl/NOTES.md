# Firecrawl — notes

**Source:** [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) @ `30db9e2` (13 December 2026). **AGPL-3.0** (server and Firecrawl Local; the SDKs are documented as working with every edition). Read 13 December 2026. **Nothing copied:** use the CLI, MCP server or cloud API; its skills install from their own catalogue.

## What it does

Turns websites into clean Markdown and structured data for agents: scrape, crawl, map and search, with a browser for JavaScript pages.

- **Three ways to run it:** Firecrawl Cloud (hosted, adds search, "Interact", "Agent" and Alexandria, a paid catalogue of data tools); **Firecrawl Local** (one Rust binary on your machine: Markdown, an MCP server and the API on `localhost:3002`); or the self-hosted server.
- **Keyless:** 1,000 free cloud credits a month with no API key or signup, across MCP, CLI and API.
- **MCP server:** [firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server), run with `npx -y firecrawl-mcp` and `FIRECRAWL_API_KEY`.
- **Skills:** build skills (integrating Firecrawl into product code) live in this repo's `skills/` and are mirrored to the [firecrawl/skills](https://github.com/firecrawl/skills) catalogue; CLI skills live in `firecrawl/cli`.

## When to use it

- Feeding web pages to an agent or a RAG index at volume, when you would rather call an API than run browsers.
- Watching competitor or source pages (the vault this came from sells a weekly competitor digest with it).
- **Compared with [`scrapling-official`](../../skills/scrapling-official/NOTES.md):** Scrapling is a library you run yourself (BSD, no service); Firecrawl is a service with a local option. Pick one per project.

## Setup

```bash
npx -y firecrawl-cli@latest init --all --browser          # CLI + agent setup (cloud)
claude mcp add firecrawl -e FIRECRAWL_API_KEY=$FIRECRAWL_API_KEY -- npx -y firecrawl-mcp
cargo install firecrawl-local                             # local, no account
npx skills add firecrawl/skills --skill firecrawl-build   # the build skill
```

- **Auth:** `FIRECRAWL_API_KEY` (`fc-…`) for the cloud; none for Local.
- **Data:** cloud calls send the URLs and pages through Firecrawl's servers. Use Local for anything sensitive.
- **AGPL:** running a modified Firecrawl server as a service for others obliges you to publish your changes. Using the cloud API or an unmodified server is not affected.
- Upstream's README also suggests letting an agent fetch `firecrawl.dev/agent-onboarding/SKILL.md` to sign the user up. That gives a web page instructions over your agent; create the account yourself instead.

**Not tested here.** README and `skills/` read; nothing installed or run.
