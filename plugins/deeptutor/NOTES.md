# DeepTutor plugin — notes

**Source:** [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) @ `1961fbe` (13 December 2026), the `plugins/deeptutor/` folder, plugin version 1.0.0. Apache-2.0 ([LICENSE](LICENSE)); author HKUDS. Copied 13 December 2026.

## What it adds

Three skills (in a Claude Code and a Codex plugin manifest) for **DeepTutor**, an open-source personal AI tutor that answers from course material, with knowledge bases, memory, notebooks and a web app:

| Skill | Does |
|---|---|
| `deeptutor-setup` | Install (source or pip, the 1.7.0 modular packages), `DEEPTUTOR_HOME`, non-interactive init, provider config with credentials as environment references, OAuth provider login, `doctor` checks and troubleshooting |
| `deeptutor-knowledge-bases` | Build a RAG knowledge base: choose an embedding model, create it from documents or a folder, add documents, search, measure retrieval quality with a QA set, use it in chat |
| `deeptutor-cli` | Everyday use through the CLI: capabilities, knowledge bases, partners, memory, sessions, notebooks, providers, skills, the server and web app |

## When to use it

- Setting up a private tutor on a course's own material (the vault this came from sells one to schools), or a study assistant over a reading list.
- Building and *evaluating* a RAG knowledge base: the QA-set check in `deeptutor-knowledge-bases` is worth borrowing for any RAG build.
- **Not** a general tutoring skill: it needs DeepTutor installed.

## Install

There is no marketplace file upstream. Copy the skills you need into `~/.claude/skills/`, or load the folder as a local plugin:

```bash
cp -r plugins/deeptutor/skills/deeptutor-setup ~/.claude/skills/
```

## What it needs

DeepTutor (Python; see upstream install), model provider keys set as environment variables (the skill keeps them out of config files), and an embedding model for knowledge bases.

**Not tested here.** Files copied and read; DeepTutor was not installed.

## Changes from upstream

- **Copied.** The whole `plugins/deeptutor/` folder: both manifests, three skills, `assets/logo.png`. Unchanged.
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
