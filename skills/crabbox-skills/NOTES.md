# Crabbox skills — notes

**Source:** [openclaw/crabbox](https://github.com/openclaw/crabbox) @ `d9744dd` (15 December 2026), release line 0.81. MIT, © 2026 openclaw ([LICENSE](LICENSE)). Copied 15 December 2026. A pack of the two user-facing skills in `skills/`. **Not copied:** the CLI, which installs from Homebrew or a signed release.

## What it does

Crabbox gives a coding agent a separate computer for tests, builds and UI checks while it keeps editing locally: it leases a box, syncs the working tree (uncommitted changes included), runs the command, streams the output back and returns the exit code. Boxes can be a local Docker or Podman container (no account, no cloud cost), a VM, a machine you own, or a cloud box from one of many providers, on Linux, macOS, native Windows or WSL2. Warm boxes can be kept and reused; an optional coordinator holds cloud keys centrally and caps spend.

| Skill | Does |
|---|---|
| [`crabbox-quickstart/`](crabbox-quickstart/SKILL.md) | First contact: run your repo's tests in a throwaway local container, then stop the box |
| [`crabbox/`](crabbox/SKILL.md) | Day-to-day use: spot a `crabbox.yaml`, pick a provider and target, run, reuse warm boxes, read results, clean up |

## When to use it

- Running a heavy test suite away from your laptop, giving several agents their own machines, or testing on another operating system.
- Start with `crabbox-quickstart` and the local-container provider; it costs nothing.
- **Not** a security sandbox for untrusted code in itself: the quickstart says to run it in a repository you trust. Cloud providers bill you for the boxes.

## Requirements

- The `crabbox` CLI (`brew install openclaw/tap/crabbox`, or a release archive with its checksums), git, ssh, ssh-keygen and rsync.
- For local boxes: Docker or Podman. For cloud boxes: an account with that provider, or a coordinator.

## Using it

```bash
ln -s "$PWD/skills/crabbox-skills/crabbox-quickstart" ~/.claude/skills/crabbox-quickstart
crabbox doctor --provider local-container
crabbox run --provider local-container -- uname -a
```

**Not tested here.** Files copied and read; the CLI was not installed.

## Changes from upstream

- **Copied unchanged.** `skills/crabbox/` and `skills/crabbox-quickstart/`.
- **Left out.** `.agents/skills/` (copies of the same two plus `autoreview`, which calls OpenClaw's shared skill install).
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
