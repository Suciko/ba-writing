#!/usr/bin/env python3
"""Validate the minimal public BA-writing Skill structure."""

from __future__ import annotations

import sys
from pathlib import Path


REQUIRED = (
    "SKILL.md",
    "agents/writer.md",
    "knowledge/public-writing-contract.md",
    "templates/scene-card.template.json",
    "scripts/assemble_prompt.py",
)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors: list[str] = []
    for relative in REQUIRED:
        if not (root / relative).is_file():
            errors.append(f"缺少文件：{relative}")

    skill_file = root / "SKILL.md"
    if skill_file.is_file():
        text = skill_file.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "\nname: ba-writing\n" not in text or "\ndescription:" not in text:
            errors.append("SKILL.md 缺少有效的 name/description frontmatter")

    if errors:
        print("\n".join(f"错误：{error}" for error in errors), file=sys.stderr)
        return 1
    print("PASS: ba-writing public skill")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
