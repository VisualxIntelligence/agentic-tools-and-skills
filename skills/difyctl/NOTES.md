# difyctl — notes

**Source:** [langgenius/dify](https://github.com/langgenius/dify) @ `1d0521d` (13 December 2026), the `skills/difyctl/` folder. **Modified Apache-2.0**, © 2025 LangGenius, Inc. ([LICENSE](LICENSE)). Copied 13 December 2026. The official skill for Dify's CLI and MCP tools.

> **Licence caution.** Dify's licence is Apache-2.0 plus extra conditions: you may not run Dify's source as a **multi-tenant service** (one tenant = one workspace) without a written licence from LangGenius, and you may not remove or change the **logo and copyright** in Dify's web console. These bind anyone self-hosting Dify, not the use of this skill's text. LangGenius also reserves the right to change the licence. Check both before an Al Jazeera or client deployment that serves several teams or customers from one Dify install.

## What it does

Lets an agent operate a Dify server: find and run any operation the server publishes, and **build, test, publish and change Workflow and Chatflow apps** with the human approving each stage.

- **Two ways in:** the `difyctl` CLI, or the Dify server's own MCP tools (`dify_find`, `dify_read`, `dify_write`, `dify_destructive`, `dify_skill`). The skill picks one and stays on it for the whole task (`references/mcp.md`).
- **Discovery, not memorised commands:** the server publishes a catalogue of operations, and the agent looks each one up (`difyctl help <words> --json`) instead of assuming names that may have changed.
- **A gated build flow** (`references/build-workflow.md`): spec → plan → build slice by slice → hand over, with requirement ids (`R1`, `R2`…) carried through, the human approving each gate, and nothing published without a yes. It forbids quiet substitutes: no HTTP Request or Code node in place of a missing tool, no prompt text in place of a knowledge base.
- **App YAML (DSL)**, plugin, model and credential checks, file uploads, job polling, error codes.
- **Workspace skills** (`references/workspace-skills.md`): Dify workspaces hold `SKILL.md` skills with drafts and published versions; difyctl imports, exports and publishes them. So skills from this repo can be loaded into a Dify workspace.
- **Agent-safe login** (`references/setup.md`): device flow with `--no-browser --no-wait`, then the agent ends its turn and resumes once the human has approved. No polling, no token in the chat.

## When to use it

- Building or changing a Dify Workflow or Chatflow app from a description, with the agent doing the node work and you approving.
- Running Dify apps, checking which plugins, models and knowledge bases a workspace has, or managing workspace skills from Claude Code.
- **Not for** chat, agent or completion apps over MCP (not supported yet; difyctl can run them). **Not for** deploying or administering the Dify server itself: see [`tools/dify`](../../tools/dify/NOTES.md).

## Requirements

- A Dify server you can log in to (self-hosted or Dify Cloud), with the app's **Service API** on for each app the agent should reach.
- **Either** the `difyctl` binary, matched to the server's version (see [`tools/dify`](../../tools/dify/NOTES.md) for install), **or** the Dify MCP endpoint (`/openapi/v1/mcp`, needs `OPENAPI_ENABLED=true` on the server) connected in the host with a personal access token (`dpat_…`).
- Destructive operations have no confirmation prompt; the skill tells the agent to confirm with the human first.

## Using it

Install the skill (see [`../README.md`](../README.md#installing-a-skill)), or let difyctl write its own built-in copy: `difyctl install skills ~/.claude/skills`. Upstream also offers `npx skills add langgenius/dify --skill difyctl -g`.

Then, for example: "Build a Dify workflow that takes a news article URL, summarises it in Arabic and English, and returns three headline options."

**Tested here 13 December 2026:** checked statically only. All 13 Markdown files present; every relative link resolves; the longest file is 76 lines (upstream's own rule: maps under 60 lines, leaves at most 2 hops from `SKILL.md`). **Not run:** difyctl was not installed (running its remote install script was blocked in this session) and no Dify server was available.

## Changes from upstream

- **Copied.** The whole `skills/difyctl/` folder: `SKILL.md` and `references/`. Unchanged.
- **Added.** Dify's root `LICENSE` (the skill folder has none of its own) and this `NOTES.md`.
- **Left out.** `skills/README.md` upstream (rules for changing the skill; summarised in [`../../docs/techniques.md`](../../docs/techniques.md#11-rules-learnt-from-surveys)).
