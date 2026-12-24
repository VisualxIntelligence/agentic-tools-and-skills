# Working with Claude Opus 5.6 — effort, cost, migration and prompts

**Our own writing (MIT), 25 December 2026.** Started from seeco's X article "Claude Opus 5.6: The Full Breakdown" ([@seeconvm, 22 December 2026](https://x.com/seeconvm/status/2135124526451294633)), then checked against Anthropic's documentation and Artificial Analysis. The article links to no repository and nothing is copied from it. Anthropic's ready-made prompt texts are linked, not reproduced. The motion half is in the sibling repo's [Opus 5.6 motion guide](https://github.com/VisualxIntelligence/motion-tools-and-skills/tree/main/docs/guides/opus-5-6-motion).

Read this when choosing a model or effort level, moving an app or agent to `claude-opus-5-6`, or fixing a prompt that behaves differently on it. Prices and limits are as of 25 December 2026.

## First hour

1. **Claude Code: set effort again.** Opus 5.6 starts at medium, and a level or auto-compact window saved for 5.5 does not carry over (Claude Code 2.1.354). Run `/effort`, then `/autocompact` if you had one set.
2. **Clean out old rules.** `/doctor` includes a prompt audit of CLAUDE.md, skills and memory. Rules written for older models, such as "drop grammar for brevity", make 5.6 write worse.
3. **Check effort lines in our own skills and subagents.** A fixed `high` or `xhigh` was chosen for another model.
4. **Audit API projects without editing them:** `/claude-api list what breaks moving to claude-opus-5-6. Don't edit code.`

## Which effort

| Effort | AA index | Cost per task | Minutes per task | Use for |
|---|---|---|---|---|
| low | 59 | $1.42 | 4.2 | named fixes, subagents, extraction; try it on daily work |
| medium (default) | 59 | — | 4.6 | everything until it falls short |
| high | 61 | — | 5.8 | planning; review where a miss is costly |
| xhigh | 62 | $3.35 | 8.8 | long agentic coding; a bug that beat medium twice |
| max | 65 | about $11.40–11.60 | 25.9 | one hard problem worth paying for |

The numbers are Artificial Analysis' Intelligence Index v5.1, run with Anthropic's fallback on; a dash means we found no figure. The "use for" column is our judgement. For comparison, Opus 5.5 at max scored 55 at $12.22 a task, and Fable 5.2 at max 62 at $32.63.

- **Low and medium tie on this index, not on every job.** It is an average over many tests. Try both on your own task and compare quality, tokens and cost.
- **Low or medium with "just give me the number" can be wrong.** Ask it to work the sum out first, or give it a tool.
- **Knowledge work did not improve.** On AA-Briefcase, Opus 5.6 scored 1758 against 1789 for Opus 5.5, and Sonnet 5.6 scored 1732 against 1804 for Sonnet 5.5. For reports and briefs, test both generations before switching.

## Opus or Sonnet

| | Opus 5.6 | Sonnet 5.6 |
|---|---|---|
| Input / output per million tokens | $4 / $20 | $2 / $10 |
| Cache read | $0.20 | $0.10 |
| AA index at max | 65 | 59 |
| AA cost per task at xhigh | $3.35 | $2.80 |
| Give it | anything visual or spatial, computer use, long refactors | checking documents, slide edits, high-volume runs, subagents |

Sonnet's lower price does not always mean a cheaper task: at xhigh the gap is small, and Opus at low ($1.42) costs about the same as Sonnet at high ($1.40) and scores 59 against 54.

## Moving an API app from Opus 5.5

These return an error or change the result. Links go to the [migration guide](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide).

| Change | Do |
|---|---|
| 30-day data retention is required, unless the organisation is eligible for zero retention | Check **before** switching, above all for client work under an agreement |
| Editing an earlier turn, the system prompt or the tool list returns a 400 | Keep history append-only. Send every thinking block back, empty ones too. Put new instructions in a new message. Pin MCP tool lists (beta) |
| New stop reason `schema_enforcement_failed` | Read `stop_reason` before parsing JSON or running a strict tool |
| Nonstandard schema keywords return a 400 | Replace `nullable` with `anyOf` including `{"type": "null"}` |
| MCP server names with a colon, such as `localhost:8080`, are rejected | Use letters, digits, `-` and `_` |
| `speed: "fast"` errors where fast mode isn't offered | Remove it, or check availability first |
| Batch output over 128,000 tokens errors | The 300K beta header does nothing on 5.6 |
| Bedrock rejects `computer_20251124` | Move to `computer_toolset_20260801` |

These raise no error and still catch people out:

- **Thinking summaries arrive after the thinking ends.** Reset idle timeouts on any event; an empty `thinking_delta` comes about once a second. Thinking titles (beta) give a progress line instead.
- **Context editing no longer warns the model** before clearing old tool results. Save what the agent needs, or list the tool in `exclude_tools`.
- **Compaction summaries are longer.** Set `max_tokens` to at least 16,000, or 64,000 at xhigh and max.
- **Thinking counts towards `max_tokens`.** Use 128,000 and streaming for agentic coding.
- **5.6 mixes server and client tool calls in one reply more often.** Answer those with only `tool_result` blocks.

## Refusals and fallback

A classifier can stop a request. The API returns a normal response with `stop_reason: "refusal"` and usually `stop_details.category`. Against 5.5, expect more stops in biology (`bio`), cryptography and related maths (`cryptanalysis`) and LLM pretraining (`frontier_llm`). Anthropic says biology and security stops affect under 0.5% of sessions, and the others under 0.1%.

- Handle the refusal in code, and set `fallbacks: "default"` with the `server-side-fallback-2026-07-01` beta header. The API then retries on the older model chosen for that category. **On the API this is off until you turn it on.**
- Some categories are never retried. One is `reasoning_extraction`: **don't ask the model to write out its chain of thought.** Check old prompts for "show your full reasoning".

## Prompt fixes, only for what you see

Anthropic's advice is to keep 5.5 prompts and add a fix only where a behaviour appears. Its texts are for apps that call the API. **Claude Code writes its own prompts, so don't paste them there.** The article leaves that out, along with the side effects below.

| You see | Fix | Measured effect | Side effect |
|---|---|---|---|
| [Reads far more than needed](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#keep-research-focused) | Ask for narrow searches and small tool output | 10–33% cheaper on research and documents | Slightly lower scores on web research and workflows. Not for coding |
| [Starts before stating a plan](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#user-facing-progress-updates) | Ask for a one-line plan and updates | The plan reliably comes first | About 10% more output tokens |
| [Stops to ask too often](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#unnecessary-check-ins) | Say that warnings are to check, not to obey | Fewer check-ins | Follows some system and tool instructions less. Enforce hard limits in code |
| [Slow tests and builds](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#slow-commands) | Send a reminder after any command over 15 s | About 15% less time | Slightly higher cost |
| Cache expires during long commands | Use the 1-hour cache | 20–25% cheaper on those tasks | Cache writes cost more ($8 against $5) |
| [Too terse for a full record](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#full-detail-in-written-work) | Ask for no length target and nothing left out | More complete legal work | 25–35% longer, 15–25% dearer |
| [Goes over a word limit](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#word-limits) | Tell it to aim for about 70% of the limit | Nearly all replies fit | Most land about 20% under |
| [Visuals look plain](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#visual-quality) | Add "Make visuals look better." to the request | Better in most cases | 15–40% more output tokens, and slower |

Change a system prompt only for new conversations; mid-conversation it triggers the 400 above. Time estimates assume Claude does the work, so say when people will.

## What we could and couldn't confirm

- **Confirmed at the source:** everything under Moving, Refusals and Prompt fixes (Anthropic's docs); the index and cost figures (Artificial Analysis); Claude Code's effort reset (changelog 2.1.354, through sites that republish it).
- **Not confirmed:** the article's claim that Opus 5.5 still leads Claude models on GDPval, its Vals AI ranking, and its Hacker News reports.
- **Not tested here:** the API changes and the prompt fixes. No API calls were made for this guide.
