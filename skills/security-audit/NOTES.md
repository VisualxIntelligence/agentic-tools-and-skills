# security-audit — notes

**Source:** [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) @ `b76cf16` (9 December 2026), the `skills/security-audit/` folder. MIT, © 2025–2026 Cloudflare, Inc. ([LICENSE](LICENSE)). Copied 13 December 2026.

## What it does

A defensive, source-first security reviewer for code. It finds vulnerabilities that cross a real trust boundary and reports each with source evidence, a safe reproduction, a priority and the smallest fix. It is guidance by default: loading it does not start an audit or write files.

| Mode | When | Cost (upstream's measurements) |
|---|---|---|
| **Guidance** | A security question or a focused review | Reads only the relevant reference files |
| **Diff review** | One change: a diff, branch, PR, or uncommitted work, in a session or in CI (`diff-review/examples/` has GitHub Actions and GitLab CI) | 1 agent, minutes |
| **Unit review** (default full audit) | "Audit this repo": files split into ~12-file units, one read-only reviewer each, then merged, second-checked and cross-checked | 50–65 agents, 1–2.5 h, about $17–51 for a medium repo at medium effort |
| **Six-phase audit** | When owners need reproduced findings and a coverage ledger | 120–150 agents, 6–9 h |
| **Threat model draft** | "Write a threat model for this repo" | One read-only pass, one file |

- `advise.cjs --repo <checkout>` reads the repo (runs no code, fetches nothing) and prints the steps, agent and hour estimates, blind spots and questions to ask first.
- 20 reference files by attack class: web and auth, AI and LLM apps, client side, cloud and deployment, supply chain, memory safety, data isolation, protocols, resource exhaustion and more.
- Node scripts (no dependencies) split units, build review packets, merge results, validate findings against `report-schema.json` and gate a CI diff review.
- The **dependency check** is the one step that sends data out (package names and versions to OSV), and it asks first.

## When to use it

- Reviewing a PR or change for security before merging, including AI-written code.
- A full audit of a codebase you own, before a launch or after a big change. Findings are leads from reading code, not proof: confirm before acting.
- Writing a first threat model for a repo.
- **Not for** testing a live system you don't own. It reads source; it is not a scanner or an exploit tool.

## Requirements

- An agent harness **with subagents** (Claude Code, OpenCode, Codex, or Pi / oh-my-pi). A full audit starts dozens of reviewers, so check usage limits first.
- Node.js 18+ and git. No other dependencies.
- Upstream asks for a **copy with links resolved**, not a symlink: a skill that changes during an audit mixes two versions (`plan-units.cjs` warns about it).

## Using it

```bash
cp -rL skills/security-audit ~/.claude/skills/security-audit        # macOS / Linux / WSL
```

```powershell
Copy-Item -Recurse "skills\security-audit" "$env:USERPROFILE\.claude\skills\security-audit"
```

Then, for example: "Security-review this branch against main" (diff review) or "Run a full security audit of this repository" (unit review).

**Not tested here.** Files copied and read; no audit was run, and the bundled tests were not run (auto mode blocked running code downloaded from these repos in this session). Upstream reports tested runs on Claude Code 2.1.318 (18–19 min on a 5-unit repo).

## Changes from upstream

- **Copied.** The whole `skills/security-audit/` folder: `SKILL.md`, 20 reference files, scripts and their `*.test.cjs` tests, `report-schema.json`. Unchanged.
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
- **Left out.** `bench/` (the benchmark and a lean audit variant) and the repo `README.md`.
