# OpenSEO — notes

**Source:** [every-app/open-seo](https://github.com/every-app/open-seo) @ `e00d5d6` (9 December 2026). MIT, © every-app. Read 13 December 2026. **Nothing copied:** install the plugin from its marketplace; OpenSEO itself is an app you run or use hosted.

## What it adds

OpenSEO is an open-source alternative to Semrush and Ahrefs (keyword research, rankings, backlinks, site audits) with an MCP server. Its plugin connects Claude to it and adds 12 skills:

`seo-project-setup`, `keyword-research`, `keyword-clustering`, `competitor-analysis`, `competitive-landscape`, `seo-audit`, `local-seo`, `link-prospecting`, `seo-report`, `seo-coach`, `ai-prompt-research`, `ai-visibility-audit`.

The plugin's `.mcp.json` points at the hosted server, `https://app.openseo.so/mcp` (HTTP). Self-hosted instances expose their own `/mcp`.

## When to use it

- SEO research, audits and monthly reports for a site you manage, driven from Claude.
- The vault this came from sells a $499 audit, then a monthly scorecard, with it.
- For visibility in AI answers (ChatGPT, Perplexity), use [`skills/aeo`](../../skills/aeo/NOTES.md); OpenSEO's two `ai-*` skills overlap with it.

## Install

```text
/plugin marketplace add every-app/open-seo
/plugin install openseo@openseo
```

## What it needs

- **SEO data costs money:** a DataForSEO API key (pay per use), or a treg account that includes DataForSEO.
- **Hosting:** the hosted app, or self-host with Docker, on Cloudflare, or through EveryApp (Cloudflare's $5/month plan). Self-hosting uses email and password accounts; put Cloudflare Access or a private network in front if it holds client data.

**Not tested here.** Tree, plugin and `.mcp.json` read; nothing installed.
