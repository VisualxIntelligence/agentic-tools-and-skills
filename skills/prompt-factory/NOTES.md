# prompt-factory — notes

**Source:** [alirezarezvani/claude-code-skill-factory](https://github.com/alirezarezvani/claude-code-skill-factory) @ `ba18b31` (12 Nov 2025), the `generated-skills/prompt-factory/` folder. MIT, © 2025 Reza Rezvani ([LICENSE](LICENSE)). Copied 18 December 2026.

## What it does

Writes one long, structured prompt ("mega-prompt") for a role and a task, for use in another chat or another model. It asks 5–7 questions first (role, domain, goal, audience, output, constraints), always, even when the request seems clear. Then it writes the prompt in the chosen format, checks it against a 7-point list and reports its token count. It does **not** do the work the prompt describes; it stops after the prompt.

- **69 role presets across 15 domains.** Under `templates/presets/` (business, creative, creative-media, design, executive, finance, HR, legal, manufacturing, R&D, regulatory, research, technical and others). Each sets a role, its tools, specialisations, goals and output types. The creative-media set has copywriter, SEO specialist, social-media manager and video producer.
- **Four output formats.** XML, Claude, ChatGPT and Gemini style.
- **Core and advanced modes.** Advanced adds test scenarios and prompt variations.
- **Scripts (Python standard library only).** `generate_prompt.py`, `validator.py` (the quality gates and a token estimate), `optimizer.py` (shortens a prompt towards a token target) and `batch_generator.py`.

## When to use it

- You need a reusable system prompt for a role, to paste into a Claude Project, a custom GPT, a Gemini Gem or an agent's system prompt (a "LinkedIn social-media manager" project, a "video producer" assistant for a client).
- You want a checklist-driven first draft of a long prompt, then edit it by hand.
- **Not for prompts to image or video models** (Higgsfield, Seedance, MAGI-2, ElevenLabs music). The presets are job roles, not shot or style vocabularies. Use the prompt libraries in motion-tools-and-skills.
- **Not for short, one-off prompts.** The 5–7 mandatory questions and a 1,100-line `SKILL.md` are heavy for that.

## Requirements

Python 3.8+ for the optional scripts; no packages. Nothing else: the skill itself is instructions and templates.

Cautions: the presets were written in November 2025. Some tool lists are dated (the copywriter preset still lists Google Optimize, which Google shut down in 2023). Read a preset before you trust its tool or platform lists. `SKILL.md` is long (about 1,100 lines), so it uses a lot of context when it triggers. Its `description` says what it does but not when to use it (the repo check warns about this), so it may not trigger on its own; name it in the request ("use prompt-factory to…").

## Using it

```bash
cp -r skills/prompt-factory ~/.claude/skills/
```

Then ask:

> I need a system prompt for a social-media manager who turns AI news into LinkedIn posts for a broadcast-media audience. Claude format.

**Not tested here.** The files were read, not run.

## Changes from upstream

- **Copied.** `SKILL.md`, `README.md`, `HOW_TO_USE.md`, `CHANGELOG.md`, `references/`, `scripts/`, `templates/`, `examples/` and `requirements.txt`, unchanged. The repository's root `LICENSE` was added to the folder.
- **Left out.** The empty `outputs/` folder and the upstream ZIP of the same skill.
- **Added.** This `NOTES.md`.
