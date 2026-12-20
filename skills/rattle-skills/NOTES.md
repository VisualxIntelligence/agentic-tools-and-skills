# rattle-skills — notes

**Source:** [anthropics/rattle](https://github.com/anthropics/rattle) @ `3237c14` (17 December 2026, the single "Initial release" commit), the `skills/` folder. Apache-2.0, © 2026 Anthropic PBC ([LICENSE](LICENSE), [NOTICE](NOTICE)). Copied 20 December 2026.

## What it does

A pack of two skills that teach an agent to work in Anthropic's Rattle toolchain: Rattle, a Rust-like, dependently typed language whose functions carry `requires` / `ensures` contracts, and AnTT, the proof checker those contracts and proofs are written in. A Rattle build fails unless every proof checks, and the proofs are carried down to the x86-64 executable by verified backends.

| Skill | Does |
|---|---|
| [`rattle`](rattle/SKILL.md) | Write, prove and speed up Rattle programs (`.rt` files, with `specs/` and `proofs/` in AnTT): the edit → `bazel run //PKG:NAME.dev` → read open goals → add an invariant or lemma loop, crate layout, Bazel rules, and fast code under a fixed spec. References: `errors.md` (proof errors), `lemmas.md` (the lemma library), `large.md` (big crates) |
| [`antt`](antt/SKILL.md) | Write, check and fix AnTT definitions and proofs (`.antt` files, `antt-project.json`): project layout, the `antt check` / `info` / `type` / `nf` commands, and the syntax and tactic differences from Lean and Agda |

Worth borrowing for other skills: the `rattle` skill forbids getting a passing build by weakening a contract, strengthening a `requires`, or marking a proof as unproved or an axiom, and asks the agent to say which goal is open instead. The same rule fits any QA or test-gated skill (never pass by loosening the check).

## When to use it

- Writing or proving Rattle code, or AnTT definitions and proofs, inside a clone of the Rattle repository.
- Studying a spec-first, proof-gated agent loop as a pattern for other verification work.
- **Not for** ordinary Rust (use Rust's own tooling), or Lean, Agda or Coq proofs: AnTT's syntax differs and the `antt` skill warns that Lean and Agda habits give wrong text.
- **Not for production.** Upstream calls Rattle a research preview, "not maintained", "not security audited", with known holes in AnTT and Rattle. Do not use it to verify untrusted code.

## Requirements

- A clone of [anthropics/rattle](https://github.com/anthropics/rattle). The skills' paths start at that repository's root (`rattle/docs/GUIDE.md`, `ANTT/lib`), so they do nothing on their own.
- x86-64 Linux with AVX2 (on Windows, WSL2), 16 GiB of memory, about 10 GB of disk, gcc and Bazelisk installed as `bazel`.
- Building the Rattle compiler from source takes four to six hours and also needs rustup and 32 GiB of memory. `antt` alone builds with `cargo build --release -p antt`.
- No API keys or paid services.

## Using it

```bash
ln -s "$PWD/skills/rattle-skills/rattle" ~/.claude/skills/rattle
ln -s "$PWD/skills/rattle-skills/antt"   ~/.claude/skills/antt
```

Then, from the Rattle clone: "Add a contract to `examples/rounding` saying the result is within one unit of the exact value, and prove it."

Install both: `rattle` sends AnTT syntax questions to `antt`.

**Not tested here.** The files were copied and read. Rattle and AnTT were not built (the compiler needs a 4–6 hour build and 32 GiB of memory).

## Changes from upstream

- **Copied.** `antt/SKILL.md`, `rattle/SKILL.md` and `rattle/references/` (`errors.md`, `lemmas.md`, `large.md`). Unchanged.
- **Added.** The repository's root `LICENSE` and `NOTICE` (Apache-2.0 requires the NOTICE to travel with the files), and this `NOTES.md`.
- **Left out.** Everything outside `skills/`: the language, compiler, AnTT, the x86 model and the examples.
