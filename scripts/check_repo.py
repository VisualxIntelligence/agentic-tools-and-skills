#!/usr/bin/env python3
"""Consistency and secrets check for agentic-tools-and-skills.

Run from anywhere:  python scripts/check_repo.py
Exits 1 if any ERROR is found; WARN lines are advice only.

Checks
  1. Every item folder (skills/, agents/, tools/, plugins/, starters/,
     docs/guides/, docs/research/) has a NOTES.md; every prompts/ group has a README.md.
  2. Every SKILL.md has valid `name` and `description` frontmatter.
  3. Every subagent file in agents/<item>/ has `name` and `description` frontmatter.
  4. Copied folders (NOTES.md not marked "Our own" or "Nothing copied") carry a LICENSE.
  5. Relative links in our own Markdown (root files, docs/*.md, every README.md
     and NOTES.md) point to files that exist.
  6. No API keys, tokens or private keys in any text file, and no .env or
     .claude/settings.local.json in the tree.

Standard library only. To silence a secrets false positive, put
"check-repo: allow" on the same line.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ITEM_CATEGORIES = ["skills", "agents", "tools", "plugins", "starters", "docs/guides", "docs/research"]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
TEMPLATES = ROOT / "docs" / "templates"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
FENCE_RE = re.compile(r"^(```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")

SECRET_PATTERNS = {
    "Anthropic API key": re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"),
    "OpenAI API key": re.compile(r"\bsk-(?!ant-)(?:proj-)?[A-Za-z0-9_\-]{32,}"),
    "GitHub token": re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b|github_pat_[A-Za-z0-9_]{40,}"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    "Google API key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    "Hugging Face token": re.compile(r"\bhf_[A-Za-z0-9]{30,}\b"),
    "Private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
}
TEXT_SUFFIXES = {
    ".md", ".txt", ".json", ".jsonc", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".env",
    ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".sh", ".ps1", ".bat", ".html",
    ".css", ".xml", ".rb", ".go", ".rs", ".java", ".kt", ".swift", ".lua", ".sql", "",
}

errors: list[str] = []
warnings: list[str] = []


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def walk(base: Path):
    """Yield files under base, skipping vendored and build folders."""
    for p in base.rglob("*"):
        if any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        if p.is_file():
            yield p


def item_dirs(category: str):
    base = ROOT / category
    if not base.is_dir():
        return []
    return sorted(d for d in base.iterdir() if d.is_dir() and not d.name.startswith("."))


def parse_frontmatter(path: Path) -> dict | None:
    """Return frontmatter as a dict of top-level keys, or None if absent."""
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    block = text[3:end].strip("\n")
    try:  # use PyYAML when available, it handles every YAML form
        import yaml  # type: ignore

        data = yaml.safe_load(block)
        return data if isinstance(data, dict) else {}
    except ImportError:
        pass
    except Exception as exc:  # malformed YAML
        errors.append(f"{rel(path)}: frontmatter is not valid YAML ({exc.__class__.__name__})")
        return {}
    # Minimal fallback: key: value, with folded/literal blocks and quotes
    data: dict = {}
    key = None
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z0-9_\-]+):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            key, value = m.group(1), m.group(2).strip()
            if value in (">", "|", ">-", "|-"):
                data[key] = ""
            else:
                data[key] = value.strip("\"'")
        elif key and line.startswith((" ", "\t")):
            data[key] = (str(data.get(key, "")) + " " + line.strip()).strip()
    return data


def check_items():
    for category in ITEM_CATEGORIES:
        for d in item_dirs(category):
            if not (d / "NOTES.md").is_file():
                errors.append(f"{rel(d)}/: missing NOTES.md (start from docs/templates/)")
                continue
            check_licence(d)
    for d in item_dirs("prompts"):
        if not (d / "README.md").is_file():
            errors.append(f"{rel(d)}/: prompt group has no README.md")


def check_licence(d: Path):
    notes = (d / "NOTES.md").read_text(encoding="utf-8", errors="replace")
    if re.search(r"our own", notes, re.I) and re.search(r"\*\*Source:\*\*\s*Our own", notes, re.I):
        return
    if re.search(r"nothing copied", notes, re.I):
        return
    others = [p for p in d.iterdir() if p.name != "NOTES.md" and not p.name.startswith(".")]
    if not others:
        return
    lic_re = re.compile(r"^(LICEN[CS]E|COPYING)", re.I)
    found = any(lic_re.match(p.name) for p in d.iterdir()) or any(
        lic_re.match(p.name) for sub in d.iterdir() if sub.is_dir() for p in sub.iterdir()
    )
    if not found:
        errors.append(
            f"{rel(d)}/: copied material without a LICENSE file "
            "(add it, or mark NOTES.md '**Source:** Our own' / 'Nothing copied')"
        )


def check_skill_frontmatter():
    for path in walk(ROOT):
        if path.name != "SKILL.md" or TEMPLATES in path.parents:
            continue
        fm = parse_frontmatter(path)
        if fm is None:
            errors.append(f"{rel(path)}: no YAML frontmatter (needs name and description)")
            continue
        name = str(fm.get("name", "") or "").strip()
        desc = str(fm.get("description", "") or "").strip()
        if not name:
            errors.append(f"{rel(path)}: frontmatter has no `name`")
        elif not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{rel(path)}: name '{name}' must be lowercase kebab-case, at most 64 characters")
        elif name != path.parent.name:
            warnings.append(f"{rel(path)}: name '{name}' differs from folder '{path.parent.name}'")
        if not desc:
            errors.append(f"{rel(path)}: frontmatter has no `description`")
        else:
            if len(desc) > 1024:
                errors.append(f"{rel(path)}: description is {len(desc)} characters (limit 1024)")
            if "<" in desc or ">" in desc:
                errors.append(f"{rel(path)}: description contains angle brackets")
            if not re.search(r"\b(use|when)\b", desc, re.I):
                warnings.append(f"{rel(path)}: description does not say when to use the skill")


def check_agent_files():
    for d in item_dirs("agents"):
        for path in sorted(d.glob("*.md")):
            if path.name in ("NOTES.md", "README.md"):
                continue
            fm = parse_frontmatter(path)
            if fm is None:
                errors.append(f"{rel(path)}: subagent file has no frontmatter")
                continue
            for key in ("name", "description"):
                if not str(fm.get(key, "") or "").strip():
                    errors.append(f"{rel(path)}: subagent frontmatter has no `{key}`")


def own_markdown():
    files = set(ROOT.glob("*.md")) | set((ROOT / "docs").glob("*.md"))
    for path in walk(ROOT):
        if path.name in ("README.md", "NOTES.md"):
            files.add(path)
    return sorted(p for p in files if TEMPLATES not in p.parents)


def check_links():
    for path in own_markdown():
        in_fence = False
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if FENCE_RE.match(line.strip()):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for target in LINK_RE.findall(INLINE_CODE_RE.sub("", line)):
                if re.match(r"^(https?:|mailto:|#|computer:)", target):
                    continue
                target_path = target.split("#", 1)[0]
                if not target_path:
                    continue
                if not (path.parent / target_path).exists():
                    errors.append(f"{rel(path)}:{n}: broken link -> {target}")


def check_secrets():
    for path in walk(ROOT):
        r = rel(path)
        if path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example"):
            errors.append(f"{r}: .env file in the tree; keep it local and commit .env.example")
        if r.endswith(".claude/settings.local.json"):
            errors.append(f"{r}: local Claude Code settings must not be committed")
        if path.suffix.lower() not in TEXT_SUFFIXES or path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            if "check-repo: allow" in line:
                continue
            for label, pattern in SECRET_PATTERNS.items():
                if pattern.search(line):
                    errors.append(f"{r}:{n}: possible secret ({label}); remove it and rotate the key")


def main() -> int:
    check_items()
    check_skill_frontmatter()
    check_agent_files()
    check_links()
    check_secrets()
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
