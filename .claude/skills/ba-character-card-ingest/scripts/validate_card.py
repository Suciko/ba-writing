#!/usr/bin/env python3
"""Validate the public character-card structure without analysing source text."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


FIELDS = ("name", "identity", "voice", "relationships", "writing_boundaries")


def valid_value(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    return isinstance(value, list) and bool(value) and all(
        isinstance(item, str) and bool(item.strip()) for item in value
    )


def validate(card: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field in FIELDS:
        if field not in card:
            errors.append(f"缺少字段：{field}")
        elif not valid_value(card[field]):
            errors.append(f"字段不能为空且类型不正确：{field}")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("用法：validate_card.py <character-card.json>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        card = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"错误：找不到人物卡：{path}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"错误：人物卡不是有效 JSON：{exc.msg}", file=sys.stderr)
        return 2
    if not isinstance(card, dict):
        print("错误：人物卡必须是 JSON 对象", file=sys.stderr)
        return 2
    errors = validate(card)
    if errors:
        print("\n".join(f"错误：{error}" for error in errors), file=sys.stderr)
        return 1
    print(f"PASS: 人物卡结构有效（{card['name']}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
