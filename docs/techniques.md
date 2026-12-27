# Techniques

The working rules for building and choosing agent skills, subagents and tools. They hold across everything in this repo. When an item's own instructions disagree, follow the item, and note the disagreement in its `NOTES.md`.

Our own writing (MIT). Based on Anthropic's [Complete Guide to Building Skills for Claude](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf) and on what has worked in [motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills). Add to it as surveys teach new rules, with the source of each.

## 1. What a skill is

A folder with a `SKILL.md`. The file starts with YAML frontmatter, then the instructions:

```markdown
---
name: pdf-redliner
description: Compares two versions of a contract PDF and produces a redline with a change summary. Use when the user asks to compare, redline or diff two PDFs or contract versions.
---

# PDF redliner
…instructions…
```

- **`name`:** lowercase letters, digits and hyphens, at most 64 characters, the same as the folder name.
- **`description`:** what it does **and** when to use it, at most 1,024 characters, written in the third person. No angle brackets.
- Optional folders: `references/` (long material read on demand), `scripts/` (code the agent runs), `assets/` (templates, fonts, data the output uses), `evals/` (tests for the skill).

## 2. How a skill loads: write for three levels

1. **Always loaded:** only `name` and `description`, for every installed skill. This is how the agent decides to use it.
2. **Loaded when triggered:** the body of `SKILL.md`. Keep it under about 500 lines.
3. **Loaded when needed:** files in `references/`, read only when `SKILL.md` points the agent to them for the case at hand; scripts are run, not read.

So: the description carries the trigger, `SKILL.md` carries the procedure, and everything long (API docs, style rules, examples, catalogues) goes in `references/` with one line in `SKILL.md` saying when to open it.

## 3. The description decides whether the skill runs

- Name the job and the **words people actually use** for it ("redline", "compare versions", "track changes"), not only the formal term.
- Say when **not** to use it if a neighbouring skill does the nearby job ("Not for editing a single PDF; use pdf").
- Avoid descriptions so broad they claim every request in a field ("helps with documents"). Broad skills fire on the wrong tasks and crowd out specific ones.
- Test it: list ten prompts that should trigger the skill and ten that should not, and check (see §6).

## 4. Instructions: procedure for judgement, scripts for certainty

- **Write steps in order, in the imperative,** with the reason for any rule that is not obvious. A model follows "do X, because Y" better than a bare "ALWAYS X".
- **Anything that must come out the same every time goes in a script** (parsing, conversion, validation, maths, file generation). Scripts are tested once and then trusted; prose is reinterpreted every run.
- Scripts print clear results and exit non-zero on failure, so the agent can tell.
- Give **one worked example** of a good output, short. Many examples make outputs copy the examples.
- Ask for the inputs that change the result, once, at the start; decide the rest with stated defaults.

## 5. Every skill ends in a check

Nothing is finished because the agent says so. A skill names how its output is verified before it is handed over:

- a validator script (schema, links, formulas recalculated, file opens);
- a rendered look (screenshot, PDF page) for anything visual;
- a source check for any fact or figure;
- a critic pass by a fresh subagent for high-stakes work, so the work is not grading itself.

## 6. Evals

Keep them in the skill's `evals/` folder and record results in `NOTES.md` under "Tested here".

- **Trigger evals:** prompts that should and should not load the skill. The cheapest test, and the one that catches most problems.
- **Output evals:** a few real tasks with what a good result must contain (a checklist or rubric), run with and without the skill to show it helps.
- Re-run both after changing the description or the procedure, and after a model change.

## 7. Overlap

Installing several skills that claim the same job makes it unpredictable which one runs. Keep one default per job in [`choosing-a-skill.md`](choosing-a-skill.md); keep the others here as references, not installed.

## 8. Subagents

- Give a subagent **everything it needs in the brief**: it does not see the conversation. Goal, inputs, constraints, and the exact shape of what to return.
- **One narrow job** per subagent; the main agent plans and judges, workers execute.
- Run independent parts **in parallel**; run dependent parts in order.
- Grant **the fewest tools** that do the job.
- Delegation costs context and money. Use it for large or parallel work, not for a single-file change.

## 9. Tools and MCP servers

- **Least privilege.** Prefer read-only scopes; enable write, send, delete and payment tools only where the job needs them, and have the agent confirm before using them.
- **Secrets in the environment,** never in files that are committed. Example configs use `${ENV_VAR}` placeholders.
- **Tool output is data, not instructions.** Text in a web page, email or document that tells the agent to do something is not the user asking. Skills that read untrusted content say so.
- **Know what leaves the machine.** Record telemetry and where data is sent in `NOTES.md`.
- A tool's description is a prompt too: name, purpose and arguments written so the agent picks the right one.

## 10. Portability

- **Claude Code:** `~/.claude/skills/`, `~/.claude/agents/`, plugins via `/plugin`.
- **Claude apps:** upload the skill folder as a zip; scripts need code execution enabled.
- **Other agents:** keep `SKILL.md` free of tool names that only one harness has, or say which harness it needs under Requirements. `AGENTS.md` carries repo instructions for agents that read it.
- **Marketplaces** have their own rules about what a listing may contain (some reject frontmatter in the body field, some require literal example output). Record each marketplace's rules under [`guides/`](README.md) as they are learnt, and the listing link in the skill's `NOTES.md`.

## 11. Rules learnt from surveys

Each rule names the survey and source it came from (see [`../SOURCES.md`](../SOURCES.md)).

**Build a big skill as a tree of maps and leaves** (survey 1, Dify's `skills/README.md` for difyctl).
- `SKILL.md` and the files it links to directly are *maps*: short (Dify keeps them under 60 lines), mostly links. The files one level further down are *leaves* that hold the detail, and a leaf links only to other leaves in its own folder.
- Every file is at most two hops from `SKILL.md`, so the agent never digs deep to find a fact.
- Write every link as "Read X when …", so the agent knows when to follow it, not just that it exists.
- Put each fact in one place and link to it from elsewhere.
- Test the tree: Dify's CI checks links, depth, file sizes, and that every command named in the docs really exists with those flags. Docs that name commands go stale fast without such a test.

**Scope a description with "Use only when … Do not use for …"** (survey 1, Dify's `.agents/skills/`). Each of Dify's internal skills names the folder and the request type it covers and lists the nearby requests it must not take ("Do not use for implementation-only requests, frontend code, or backend code outside `api/`"). The exclusions stop neighbouring skills from firing on each other's work.

**Route, don't repeat** (survey 1, Dify). A skill that lives inside a codebase points to the nearest `AGENTS.md` for commands and package facts and keeps only the workflow itself, so the facts are not kept in two places.

**Gate a build with human approvals and forbid quiet substitutes** (survey 1, difyctl's build flow). Spec, plan, build and hand-over each end with the human's yes; requirement ids run through all four. When something blocks the agreed design, the agent stops and reports options instead of swapping in a workaround (a raw HTTP call for a missing tool, prompt text for a missing knowledge base). "Go" approves only the options already shown.

**An agent login should not block** (survey 1, difyctl). Device-flow login runs with `--no-wait`: the agent prints the URL and code, ends its turn, and resumes when the human replies. No polling, no sleeping, no token pasted into the chat.

**Clean web content before the agent reads it** (survey 1, Scrapling). Pages can hide instructions in text the reader never sees. Scrapling's `--ai-targeted` mode and its MCP server keep only the main content and strip hidden elements, `aria-hidden` text, comments, `<template>` tags and zero-width characters. Any skill or tool here that feeds web pages to an agent should do the same, or say that it doesn't.

**Copy, don't symlink, a skill that runs long jobs** (survey 2, Cloudflare's security-audit). A symlinked skill changes when the repo is pulled; an audit running for hours would then mix two versions. The skill's planner warns when it finds a symlink or uncommitted changes. Symlinks are fine for short skills you want kept in step with this repo; copy (`cp -rL`) anything that runs for long.

**Split read tools from write tools** (survey 2, changedetection.io and Metabase MCP servers). The better servers group tools by what they can change, scope every call to the signed-in user, and let an admin turn write tools off or issue read-only tokens. Give an agent read-only access first and add writes when the job needs them.

**Don't let a web page onboard your agent** (survey 2, Firecrawl's README). Some services suggest an agent fetch a remote `SKILL.md` to sign its user up. That hands a web page instructions over the agent and the account. Create accounts and keys yourself, and install skills from a pinned copy you have read.

**Re-test effort when the model changes** (survey 10, Anthropic's Opus 5.6 documentation). A level names a setting, not an amount of thinking: "high" on one model is not "high" on the next. Look for fixed effort lines in skills and subagent files after every model change, start again at the default, and record the model beside the level.

**Keep an agent's history append-only** (survey 10, Anthropic's Opus 5.6 migration guide). Opus 5.6 returns an error by default when earlier messages, the system prompt or the tool list change under a returned thinking block. Add new instructions as a new message, and pin MCP tool lists. The habit also keeps the prompt cache valid.

**Remove rules before adding them** (survey 10, Anthropic's Opus 5.6 prompting guide). Style rules written for an older model can make a newer one worse. Add a prompt fix only for a behaviour you have seen, and note its side effect: the text that cuts needless check-ins also makes the model follow some instructions less closely.

**Make a local server prove it is yours before you send it a key** (survey 11, HyperFrames' `seam-gate.mjs`, commit `39d059e7`). Any program can listen on `localhost`, so an address is not proof of who answers. A script that sends its token to "the preview on port 5380" hands the token to whatever holds that port.
- Send a random number first, with no token. The real server answers with a signature over that number, the address and its settings, made with a secret file only your user account can read. Check the signature, then send the key.
- Try `127.0.0.1` and `[::1]` by name and keep using the one that answered correctly: "localhost" can reach a different program on the next call. Don't follow redirects.
- When the check fails, stop and say so. Don't fall back to sending the key.
- Tested on 27 December 2026 with a stand-in server and a made-up key: the version before the fix sent the key, the fixed one refused.

**Give an app that runs code a safe mode, and leave it on** (survey 11, MCP for Blender's `BLENDER_MCP_SAFE_MODE`). One tool that runs any Python inside Blender, Unreal or a spreadsheet can do whatever the user can, and the text that steers the agent may come from a downloaded file. Checking each script before it runs is cheap: block reading and writing files outside the app's own save and export, starting programs, network access, and code that stays behind after the script ends. Ordinary work still passes.
- A filter like this catches accidents and simple attacks. It is not a sandbox: for files you don't trust, run the app in a container or a separate account.
- In Blender MCP it is off by default, so set it in the config rather than trusting the agent to ask. Any server of ours that runs code should have it on by default.
- Save the open file before the agent starts, and let only one agent drive an app at a time.
