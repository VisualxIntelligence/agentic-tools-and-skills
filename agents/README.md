# Agents

Subagent definitions and the patterns for using several agents together. A subagent is a Markdown file with frontmatter (`name`, `description`, optional `tools` and `model`) and a system prompt as its body. The main agent hands it a narrow job; it works in its own context and returns a result.

Each folder holds the agent file (`<name>.md`) and a `NOTES.md`. Patterns that are not a single agent (orchestrator and workers, a critic loop, parallel research) go in [`../docs/guides/`](../docs/README.md) and are linked from here.

Adding one? Start from [`../docs/templates/agent.md`](../docs/templates/agent.md).

| Agent | Does | Tools it gets | Source |
|---|---|---|---|
| *(none yet)* | | | |

## Installing an agent

Claude Code loads subagents from `~/.claude/agents/` (all projects) or `<project>/.claude/agents/` (one project).

```bash
cp agents/<name>/<name>.md ~/.claude/agents/            # macOS / Linux / WSL
```

```powershell
Copy-Item "agents\<name>\<name>.md" "$env:USERPROFILE\.claude\agents\"
```

Run `/agents` in Claude Code to see it listed. The main agent delegates to it when a task matches its `description`, or you can ask for it by name.

## Rules for agents here

- **One job each.** A subagent with a vague description gets called for the wrong things, or never.
- **Least tools.** List only the tools it needs in `tools:`. A reviewer does not need `Write`; a researcher does not need `Bash`.
- **Say what comes back.** The body ends with the exact shape of the result (a list, a table, a file path, a verdict), because the main agent only sees that.
