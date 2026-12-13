# scrapling-official — notes

**Source:** [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) @ `d36a41d` (8 December 2026), version 0.5.3, the `agent-skill/Scrapling-Skill/` folder. BSD-3-Clause, © 2024 Karim Shoair ([LICENSE.txt](LICENSE.txt)). Copied 13 December 2026. The official skill, written by the library's author.

## What it does

Teaches an agent to scrape and crawl websites with the Scrapling Python library and its CLI, using the current API instead of guessing from old training data.

- **Three fetchers, one choice table** (`references/fetching/choosing.md`): plain HTTP with a real browser's TLS fingerprint and headers (`Fetcher`, `FetcherSession`); a Playwright browser for JavaScript pages (`DynamicFetcher`); and a stealth browser that passes Cloudflare Turnstile and interstitial checks (`StealthyFetcher`).
- **CLI with no code:** `scrapling extract get|post|put|delete <url> <file>` (HTTP) and `scrapling extract fetch <url> <file>` (stealth browser) save HTML, Markdown or text, optionally narrowed with `--css-selector`.
- **Parsing:** CSS, XPath, text and regex selection, `find_similar`, and an adaptive mode that relocates elements after a site's layout changes (`references/parsing/`).
- **Spiders:** concurrent, multi-session crawls with pause and resume, streaming, proxy rotation and blocking detection, plus generic and platform templates (`references/spiders/`).
- **For AI work:** `--ai-targeted` keeps only main content and strips hidden text that could carry prompt injection; a guide to feeding scraped pages into RAG (`references/building-rag-systems.md`); the MCP server reference (`references/mcp-server.md`, see [`tools/scrapling-mcp`](../../tools/scrapling-mcp/NOTES.md)).
- Four runnable examples (`examples/`): an HTTP session, a browser session, a stealth session and a spider.

## When to use it

- Any scraping, crawling or extraction job, especially when the agent's own web fetch fails, the page needs JavaScript, or the site blocks plain requests.
- Writing scrapers or spiders in Python that someone will keep and run again.
- Pulling articles, listings or reports into Markdown for research, monitoring or a RAG index.
- **Not for** clicking through a site you are signed in to as yourself: use a browser tool (Claude in Chrome, the built-in browser). **Not for** sites that offer an API or a data export: use that.

## Before you scrape: law, terms and newsroom policy

Scrapling is built to get past anti-bot protection. Being able to does not mean you are allowed to.

- Read the site's terms and `robots.txt`; many forbid automated access, and passing a Cloudflare challenge can breach them.
- Keep request rates low and identify the job internally; a crawl from a company network is the company's traffic.
- Personal data in scraped pages falls under data-protection law (GDPR, Qatar's PDPPL and others).
- For Al Jazeera or MAKEENA work, check with legal or the editorial standards team before scraping a site that blocks bots, and before republishing anything scraped. Copyright in the scraped text stays with its owner.

The upstream MCP guide ends with the same list ("Legal and Ethical Considerations").

## Requirements

- Python 3.10+, in a virtualenv: `pip install "scrapling[all]>=0.5.3"`.
- Browser fetchers: run `scrapling install --force` once (downloads Chromium/Camoufox builds and system dependencies).
- Or Docker: `docker pull pyd4vinci/scrapling` (CLI only, no Python code).
- Proxies and remote browsers (CDP) are optional; the skill asks for them only when the user supplies them.

## Using it

Install the skill (see [`../README.md`](../README.md#installing-a-skill)), then ask, for example: "Scrape the headlines and links from this page into a CSV" or "Write a spider that crawls this site's job listings and saves them as JSON".

```bash
scrapling extract get "https://example.com" page.md --ai-targeted
scrapling extract fetch "https://example.com" page.md --css-selector "article" --solve-cloudflare --ai-targeted
```

The skill tells the agent to always pass `--ai-targeted` on the CLI.

**Tested here 13 December 2026** (Linux, Python 3.13, Scrapling 0.5.3 from PyPI):
- `pip install "scrapling[ai]==0.5.3"` installed; `scrapling` and `scrapling-mcp` on the path.
- The parser read a local HTML page: CSS selection and `find_by_text` returned the expected values.
- `scrapling extract get https://example.com page.md --ai-targeted` fetched (200) and saved clean text.
- `examples/01_fetcher_session.py` ran and collected 100 quotes from 10 pages of quotes.toscrape.com.
- **Not tested:** the browser fetchers (`scrapling install` was not run, so no Playwright or stealth browser), Cloudflare solving, spiders, proxies.

## Changes from upstream

- **Copied.** The whole `agent-skill/Scrapling-Skill/` folder: `SKILL.md`, `references/`, `examples/`, `LICENSE.txt`. Unchanged.
- **Renamed.** The folder, from `Scrapling-Skill` to `scrapling-official`, to match the skill's `name:` and this repo's kebab-case rule. No file inside was changed.
- **Left out.** `agent-skill/Scrapling-Skill.zip` (a packaged copy of the same folder) and `agent-skill/README.md` (install routes: the zip, `clawhub install scrapling-official`, `npx skills add D4Vinci/Scrapling --skill scrapling-official`).
- **Added.** This `NOTES.md`.
