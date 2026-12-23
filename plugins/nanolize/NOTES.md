# nanolize — notes

**Source:** [NVlabs/nanolize](https://github.com/NVlabs/nanolize) @ `b184db3` (21 December 2026), version 1.1. Apache-2.0, © 2026 NVIDIA CORPORATION & AFFILIATES. Read 23 December 2026. **Nothing copied:** install from its own marketplace.

## What it does

Rewrites a whole repository into a **smaller one that behaves the same**, and shows the evidence. It maps what the code does, lets you choose which features to keep, records how the original behaves, has a fresh agent write a new version, and compares the two until every check passes.

- **Results it publishes:** 23 repositories, on average 45% fewer tokens for nine full Python projects and 59% fewer for fourteen in other languages. These are the authors' own figures.
- **Video mode** (`product=video`): for a repo that renders a film. It keeps only what the render reads, and accepts the new version only if the film looks the same and the sound is identical. Upstream says it rarely halves the code.
- **Your repo is not touched.** The new version lands under `nanolize-runs/<repo>/`.
- **"Every check passed" is not "identical".** Upstream says so itself: whatever no test covers can change.

**What the plugin adds**

- **Four skills:** `nanolize`, `nanolize-run`, `nanolize-product`, `simplify-code`.
- **One MCP server, `nanolize`:** its tools start and cancel rewriting jobs, run the target project's own commands, and open a progress page on this machine.
- **No hooks.**

## When to use it

- **A repo that an agent over-built** and that you now have to maintain or keep loading into context. Smaller source costs less in every later session.
- **Not for this library.** These repos are mostly documents and other people's code.
- **Not for a small script.** Ask Claude to simplify it, with [`nano-coding`](../../skills/nano-coding/NOTES.md) installed.
- **Not without tests, or a clear render, to compare against.** It can write its own tests, but that is weaker evidence.

## Setup

**On Windows, run it inside WSL2.** With Claude Code it needs bubblewrap, a Linux sandbox program. macOS is only partly covered.

```bash
sudo apt install bubblewrap
uv tool install --python 3.12 git+https://github.com/NVlabs/nanolize.git
claude plugin marketplace add https://github.com/NVlabs/nanolize.git
claude plugin install nanolize@nanolize
```

```text
/nanolize:nanolize path/to/repo                       # choose the features to keep
/nanolize:nanolize path/to/film-repo product=video    # keep the film the same
```

- The folder must be a Git checkout with everything committed.
- `nanolize stop` shuts down anything left running.

## Limits

- **It spends a lot of tokens.** One run starts several agents (planner, author, test designers) and repairs until the checks pass. Try it on a small repo first and watch the usage; skip `unattended=on` until you know the cost.
- **`product=video` starts at once.** Typing the command is the go-ahead to run the project's build and render commands, with no confirmation step. Use it only on code you trust.
- Yarn Plug'n'Play and Bun projects are not supported.

**Not tested here.** README, product-mode guide, plugin manifest and skill files read; nothing installed or run.
