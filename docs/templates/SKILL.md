---
name: skill-name
description: Does X to Y and produces Z. Use when the user asks to <the words they actually type>, or hands over <kind of input> and wants <result>. Not for <nearby job>; use <other skill>.
---

# Skill name

One sentence: what this skill produces and for whom.

## Before starting

Ask for the inputs that change the result, once, in a single question:

- <input 1>
- <input 2>

Decide everything else with these defaults, and say which defaults were used: <defaults>.

## Steps

1. **<Verb the first step>.** <What to do, and why if it is not obvious.>
2. **<Run the script>.** `python scripts/<script>.py <args>` — it prints <what> and exits non-zero on <failure>.
3. **<Next step>.** For <special case>, read `references/<file>.md` first.

## Output

<The exact shape of the result: file type and name, sections, length.>

A short example of a good result:

```text
<example>
```

## Check before handing over

- [ ] <Validator script passes / file opens / renders correctly>
- [ ] <Every fact and figure traced to a source>
- [ ] <Specific failure this skill tends to produce is absent>
