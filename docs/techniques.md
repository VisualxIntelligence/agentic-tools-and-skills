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
