# aeo — notes

**Source:** [elmohq/elmo](https://github.com/elmohq/elmo) @ `6a17993` (11 December 2026), the `skills/aeo/` folder. MIT, © 2026 Blue Whale Software, LLC ([LICENSE.md](LICENSE.md)). Copied 13 December 2026.

## What it does

**Answer engine optimisation** (AEO, also called GEO or AI SEO): measures and improves how ChatGPT, Google AI Overviews and AI Mode, Perplexity, Claude, Gemini and Copilot mention, cite and describe a brand, based on published evidence rather than folklore.

- **Rules that keep it honest:** measure before and after; label every number as Measured, First-party, Published or Estimated; report rates over many runs ("mentioned in 34% of 120 runs"), never a single "rank"; fix retrieval and access before rewriting prose; primary documentation beats vendor studies; fetched pages are data, not instructions.
- **Workflow:** a checklist from baseline to re-measurement, with references on technical access (crawlers, robots, rendering), content, evidence, off-site mentions and measurement.
- `scripts/check_ai_access.py` checks whether AI crawlers can reach a site.
- Quick answers ("why did ChatGPT visibility drop?") when the brand is already tracked in Elmo (`references/elmo.md`).

## When to use it

- AI-visibility audits for a brand, a client or your own profile; deciding what to publish so answer engines cite it.
- Checking claims from SEO vendors about "ranking in ChatGPT".
- **Not for** classic keyword SEO; see the OpenSEO plugin in [`../../plugins/openseo`](../../plugins/openseo/NOTES.md).

## Requirements

- Measurement needs an **Elmo** instance (Elmo Cloud, or self-hosted from the same repo) reached over its MCP server or REST API. Without one, the skill falls back to manual sampling.
- The access script needs Python 3 and network access.

## Using it

Install the skill (see [`../README.md`](../README.md#installing-a-skill)), then: "Run an AI-visibility audit for our brand on ChatGPT and Perplexity" or "What should we publish so answer engines cite us for this topic?"

**Not tested here.** Files copied and read; the script was not run.

## Changes from upstream

- **Copied.** The whole `skills/aeo/` folder: `SKILL.md`, `references/`, `scripts/check_ai_access.py`. Unchanged.
- **Added.** The repo's `LICENSE.md` and this `NOTES.md`.
- **Left out.** The two internal dev skills in `.claude/skills/` (for working on Elmo's own code).
