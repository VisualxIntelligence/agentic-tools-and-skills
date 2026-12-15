# OpenClaw bundled skills (20 of 52) — notes

**Source:** [openclaw/openclaw](https://github.com/openclaw/openclaw) @ `46f53bb` (15 December 2026), `skills/`. MIT, © 2026 OpenClaw Foundation ([LICENSE](LICENSE)). Copied 15 December 2026. A pack of 20 skills that work outside OpenClaw; the rest are listed under "Left out".

## What it does

OpenClaw ships 52 skills with its agent. Most of them teach the agent one command-line tool well. These 20 need only that tool (or nothing), so Claude Code can use them too:

| Skill | Does | Needs |
|---|---|---|
| [`mcporter/`](mcporter/SKILL.md) | List, configure, authenticate and call MCP servers from the shell | `mcporter` (npm); see [`tools/mcporter`](../../tools/mcporter/NOTES.md) |
| [`tmux/`](tmux/SKILL.md) | Drive interactive CLIs in tmux panes: send keys, capture output, wait for a prompt (two helper scripts) | tmux; **macOS/Linux/WSL only** |
| [`summarize/`](summarize/SKILL.md) | Summarise or transcribe URLs, YouTube and other video, podcasts, PDFs and local files | `summarize` CLI |
| [`oracle/`](oracle/SKILL.md) | Ask a second model to review, debug or design with selected files; dry-run token counts first | `@steipete/oracle` (npm) and a model key or browser login |
| [`spike/`](spike/SKILL.md) | Run a throwaway prototype to test feasibility or compare approaches, then report a verdict | nothing |
| [`diagram-maker/`](diagram-maker/SKILL.md) | Concept, architecture and flow diagrams as clean SVG/HTML or Excalidraw (two references) | nothing |
| [`python-debugpy/`](python-debugpy/SKILL.md) | Debug Python with pdb, `breakpoint()`, post-mortem and debugpy remote attach | Python |
| [`node-inspect-debugger/`](node-inspect-debugger/SKILL.md) | Debug Node.js with `node inspect`, breakpoints, CDP, heap and CPU profiles | Node.js |
| [`nano-pdf/`](nano-pdf/SKILL.md) | Edit a PDF from a plain-language instruction | `nano-pdf` (uv) and its model key |
| [`openai-whisper/`](openai-whisper/SKILL.md) | Local speech-to-text, no key | Whisper CLI |
| [`openai-whisper-api/`](openai-whisper-api/SKILL.md) | OpenAI transcription API (gpt-4o-transcribe, diarise, whisper-1) through a curl script | `OPENAI_API_KEY`; **audio leaves the machine** |
| [`sag/`](sag/SKILL.md) | ElevenLabs text-to-speech from the shell | `sag`, `ELEVENLABS_API_KEY` |
| [`gemini/`](gemini/SKILL.md) | One-shot Gemini CLI prompts, summaries and generation | Gemini CLI and a Google login |
| [`gog/`](gog/SKILL.md) | Google Workspace from the shell: Gmail, Calendar, Drive, Contacts, Sheets, Docs | `gog` and Google OAuth; **can send mail** |
| [`himalaya/`](himalaya/SKILL.md) | IMAP/SMTP mail: list, read, search, compose, reply, move, delete | `himalaya`; **sends and deletes mail** |
| [`notion/`](notion/SKILL.md) | Notion pages, Markdown content, data sources, comments, search, raw API | `ntn` (npm), `NOTION_API_TOKEN`; **writes** |
| [`obsidian/`](obsidian/SKILL.md) | Read, search, create and edit notes, tasks and links in an Obsidian vault | the official `obsidian` CLI; **writes** |
| [`trello/`](trello/SKILL.md) | Trello boards, lists and cards over the REST API | curl, jq, `TRELLO_API_KEY`, `TRELLO_TOKEN`; **writes** |
| [`xurl/`](xurl/SKILL.md) | X API from the shell: read, search, post, reply, DMs, media | `xurl` and an X developer app; **posts publicly** |
| [`blogwatcher/`](blogwatcher/SKILL.md) | Watch blogs and RSS/Atom feeds for new posts | `blogwatcher` (Go) |

## When to use it

- Install only the ones whose tool you have: each skill assumes its CLI is on `PATH`.
- **Debugging pair:** `python-debugpy` and `node-inspect-debugger` are the most broadly useful: they teach real debugger use instead of print statements.
- **`spike`** fits any "is this even possible?" question before a build.
- **For skills marked "writes", "sends" or "posts":** keep the agent's approval prompts on. These skills act on real accounts.
- **Not** a substitute for an MCP server you already have: if a connector does the job (Gmail, Notion), use it and skip the CLI skill.

## Requirements

- Each CLI's install line is in the skill's `metadata.openclaw.install` block (Homebrew, npm, uv or Go). Claude Code ignores that block; install the tool yourself.
- **Descriptions are terse.** OpenClaw's descriptions say what each skill does but not when to use it, so `check_repo.py` warns on all 20. If one triggers poorly in Claude Code, add a "Use when …" clause to its `description` and record the change below.
- Windows: the Homebrew-only tools (`summarize`, `sag`, `gog`, `himalaya`, `gemini-cli`, Whisper) need WSL2 or their own Windows builds. `tmux` is macOS/Linux only.

## Using it

```bash
ln -s "$PWD/skills/openclaw-skills/python-debugpy" ~/.claude/skills/python-debugpy
```

**Not tested here.** Files copied, frontmatter parsed as YAML; no CLI was installed or run.

## Changes from upstream

- **Copied unchanged:** the 20 folders above with their `references/` and `scripts/`. The OpenClaw `metadata` block (emoji, required binaries, install recipes) stays in each frontmatter; other agents ignore it. A few lines still mention OpenClaw: `node-inspect-debugger` has an "OpenClaw tips" section, `spike` defaults to `.tmp/openclaw-spikes/`, `tmux` uses an `OPENCLAW_DONE_` marker and socket-folder variable, and `openai-whisper-api` can read the key from OpenClaw's config. All still work elsewhere.
- **`peekaboo`** is taken from the Peekaboo repo itself instead (newer): [`skills/peekaboo`](../peekaboo/NOTES.md).
- **Left out (31):**
  - Tied to OpenClaw itself: `clawhub`, `control-ui`, `node-connect`, `healthcheck` (OpenClaw host hardening), `visualize` (its `show_widget` canvas), `create-template`, `create-blobster`, `coding-agent` (reports through `openclaw message send`), `github` and `gh-issues` (read OpenClaw config and session links), `skill-creator` (the account already has one with that name), `model-usage` (needs CodexBar).
  - Personal, home or consumer apps: `1password`, `apple-notes`, `apple-reminders`, `bear-notes`, `things-mac`, `blucli`, `sonoscli`, `openhue`, `eightctl`, `camsnap`, `spotify-player`, `songsee`, `gifgrep`, `ordercli`, `goplaces`, `weather`, `meme-maker`, `creative-project`, `sherpa-onnx-tts`.
  - Not copied either: the 52 contributor skills in `.agents/skills/` and the four `custodian-skills/`, which work on OpenClaw's own code and deployments.
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
