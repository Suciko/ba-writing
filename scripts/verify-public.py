#!/usr/bin/env python3
"""Run deterministic checks for the public repository without external references."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str]) -> int:
    print("+", " ".join(command))
    return subprocess.run(command, cwd=ROOT).returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="验证 ba-writing 公开仓库")
    parser.add_argument(
        "--without-contract",
        action="store_true",
        help="仅验证 Skills；供公共合同测试调用，避免递归执行。",
    )
    args = parser.parse_args()
    python = sys.executable
    commands = [
        [python, ".claude/skills/ba-writing/scripts/validate_skill.py"],
        [python, ".claude/skills/ba-character-card-ingest/scripts/validate_card.py", "examples/character-card.template.json"],
    ]
    if not args.without_contract:
        commands.append([python, "tests/public-contract/test_public_contract.py"])
    for command in commands:
        code = run(command)
        if code:
            return code
    print("PASS: public repository verification")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
