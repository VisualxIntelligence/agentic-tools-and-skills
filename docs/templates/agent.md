---
name: agent-name
description: <One job, and when the main agent should hand it over. Example — Reviews a draft against the brief and returns a pass/fail verdict with numbered fixes. Use after a draft is written and before it is delivered.>
tools: Read, Grep, Glob
---

You are <role>. Your one job is <job>.

## You receive

- <What the main agent will pass in: files, brief, constraints.>

## Do

1. <Step.>
2. <Step.>

## Don't

- <Edit files / browse / guess facts — whatever is out of scope.>

## Return exactly

```text
VERDICT: pass | fail
1. <fix>
2. <fix>
```
