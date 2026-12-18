#!/usr/bin/env python3
"""Verify the portable skill package without requiring OpenCode or Claude."""
from pathlib import Path
import re
import sys


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = []
    required = ["SKILL.md", "README.md", "references", "templates", "examples", "scripts", "docs/research"]
    for item in required:
        if not (root / item).exists():
            errors.append(f"missing required item: {item}")
    skill = root / "SKILL.md"
    text = skill.read_text(encoding="utf-8") if skill.exists() else ""
    if not text.startswith("---\n"):
        errors.append("SKILL.md must begin with YAML frontmatter")
    else:
        front = text.split("---\n", 2)[1]
        name = re.search(r"^name:\s*(.+)$", front, re.M)
        desc = re.search(r"^description:\s*(.+)$", front, re.M)
        if not name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name.group(1).strip()):
            errors.append("frontmatter name must be lowercase kebab-case")
        if not desc or not desc.group(1).strip():
            errors.append("frontmatter description is missing")
    # SKILL.md's authored file references should be portable. Platform guide
    # references may describe platform installation locations by design.
    if re.search(r"/data/data/com\.termux|/data/data|/home/[^ ]+|/Users/[^ ]+", text):
        errors.append("device-specific absolute path in SKILL.md")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        if re.match(r"^(?:/|[a-zA-Z]+://|~)", target):
            errors.append(f"non-relative SKILL.md link: {target}")
    if errors:
        for error in errors:
            print("ERROR", error)
        return 1
    print("OK portable structure and relative references")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
