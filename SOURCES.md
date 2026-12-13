# Sources

The repositories surveyed for this collection, what was taken from each, and under which licence. Every copied folder carries its upstream `LICENSE` file and a `NOTES.md` naming the source commit.

Surveys so far: 13 December 2026 (1–2).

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
