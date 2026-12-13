# Claude for Financial Services plugins — notes

**Source:** [anthropics/financial-services](https://github.com/anthropics/financial-services) @ `18162e3` (30 November 2026). Apache-2.0, © Anthropic. Read 13 December 2026. **Nothing copied:** install from the marketplace.

## What it adds

Anthropic's marketplace `claude-for-financial-services`: 19 plugins with about 112 skills, slash commands, subagents and MCP connectors to financial data providers.

| Kind | Plugins |
|---|---|
| Vertical (skills + commands for a desk) | `financial-analysis`, `investment-banking`, `equity-research`, `private-equity`, `fund-admin`, `operations` |
| Agents (one job end to end) | `pitch-agent`, `market-researcher`, `earnings-reviewer`, `meeting-prep-agent`, `model-builder`, `gl-reconciler`, `kyc-screener`, `valuation-reviewer`, `month-end-closer`, `statement-auditor` |
| Partner-built data | `lseg`, `sp-global` |
| Office | `claude-for-msft-365-install` |

## When to use it

- Financial research and analysis work: comparables, DCF and LBO models, earnings reviews, pitch books, CIMs and teasers, fund admin and month-end close.
- The vault this came from sells a business-broker "listing pack" (marketing package, blind teaser, CIM) built on these skills.
- As a reference for multi-agent plugins: the `agent-plugins/` folder shows subagents that each own one deliverable.
- **Not** financial advice. Outputs are drafts for qualified people to check; models and figures must be traced to sources.

## Install

```text
/plugin marketplace add anthropics/financial-services
/plugin install financial-analysis@claude-for-financial-services
```

## What to check

- **Data connectors** (LSEG, S&P Global and others in each plugin's `.mcp.json`) need paid subscriptions and their own credentials.
- The account already has a `finance` plugin from the knowledge-work marketplace (bookkeeping, close, SOX). It overlaps with `fund-admin`, `operations`, `gl-reconciler` and `month-end-closer`: install one side.

**Not tested here.** Tree and marketplace file read; nothing installed from this session.
