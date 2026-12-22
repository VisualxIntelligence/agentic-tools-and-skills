# Reference only: useful, but not licensed for this repo

The useful things found while surveying source repos ([`../SOURCES.md`](../SOURCES.md)) that **could not be copied here**. Either the repo has no licence, or the item is third-party material that the repo's licence does not cover. Each entry says what it is, why it is useful, and exactly where it lives upstream, so you can study it, link it, or ask the author for a licence.

**How to use this page.** Read the upstream material and learn from it. Re-implement the ideas in your own code and words, and credit the source. Do not paste the upstream code, prompts or text into this repo or into delivered work. A repo on GitHub with no licence is "all rights reserved" by default: GitHub's terms let you view and fork it on GitHub, nothing more. An `"license": "ISC"` line in a `package.json` is npm's `init` default, not a grant.

To unlock any item, open an issue on the upstream repo asking the author to add a licence (MIT or Apache-2.0).

## Entry format

```markdown
## N. <repo or item> — <reason: no licence | non-commercial | third-party content>

[owner/repo](https://github.com/owner/repo) @ `abc1234`. One or two sentences on what it is.

| What | Upstream path | Why it is useful |
|---|---|---|
| … | `path/in/repo` | … |
```

---

## 1. The GitHub Repo Offer Vault — third-party content, not a repo

"The GitHub Repo Offer Vault: 44 Paid Offers Built on Free Open-Source Repos", a public Notion page by AI Operator Academy ([link](https://western-caravel-777.notion.site/The-GitHub-Repo-Offer-Vault-44-Paid-Offers-Built-on-Free-Open-Source-Repos-4324fd47b96f81b7b7bcd602143da34e)), read 13 December 2026. No licence; the writing, offers, prices, lead signals and outreach proofs belong to its author.

| What | Where | Why it is useful |
|---|---|---|
| 44 service offers, each built on an open-source repo, with a buyer, a price, a lead signal and a "proof" to send first | The page's seven "Round" tables | Ideas for productised AI services. The repos themselves are surveyed, with licences and agent entry points, in [`guides/open-source-apps-for-agents/`](guides/open-source-apps-for-agents/NOTES.md) |
| The "free repo model" (repo → outcome → buyer → proof → price) | "The Core Idea" section | A framing for pitching an outcome instead of a tool |

The page recommends a lead-search service (treg) and links to a paid community; neither was reviewed.

## 2. Anthropic's public skills — already installed or covered

[anthropics/skills](https://github.com/anthropics/skills) @ `c82f95b` (4 December 2026), 19 skills. The licence allows copying (Apache-2.0 in the skill folders); there is just little left to copy. Most are already on this account (`docx`, `pdf`, `pptx`, `xlsx`, `mcp-builder`, `skill-creator`, `frontend-design`, `canvas-design`, `theme-factory`, `web-artifacts-builder`, `doc-coauthoring`), and `slack-gif-creator` and `algorithmic-art` are in motion-tools-and-skills.

| What | Upstream path | Why it is useful |
|---|---|---|
| `webapp-testing` | `skills/webapp-testing/` | Testing a local web app with Python Playwright scripts. [`tools/playwright-cli`](../tools/playwright-cli/NOTES.md) does the same job with less code. Its `with_server.py`, which starts one or more dev servers, waits for them, runs a test and stops them, is worth taking if a test script needs it |
| `discernment-nudge` | `skills/discernment-nudge/` | Ends a substantial answer with two or three questions that help the reader check its facts and assumptions, at most once per conversation. A good model for an editorial-check skill in a newsroom |
