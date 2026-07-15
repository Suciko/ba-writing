#!/usr/bin/env python3
"""Assemble a public, source-free writing prompt from two user-owned JSON cards."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


CHARACTER_FIELDS = ("name", "identity", "voice", "relationships", "writing_boundaries")
SCENE_FIELDS = ("title", "objective", "location", "event_chain", "length_hint")


def load_object(path: Path, label: str) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"找不到{label}：{path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"{label}不是有效 JSON：{path}（{exc.msg}）") from exc
    if not isinstance(data, dict):
        raise ValueError(f"{label}必须是 JSON 对象：{path}")
    return data


def require_fields(data: dict[str, Any], fields: tuple[str, ...], label: str) -> None:
    missing = [field for field in fields if field not in data]
    if missing:
        raise ValueError(f"{label}缺少字段：{', '.join(missing)}")
    for field in fields:
        value = data[field]
        if isinstance(value, str) and value.strip():
            continue
        if isinstance(value, list) and value and all(isinstance(item, str) and item.strip() for item in value):
            continue
        raise ValueError(f"{label}字段不能为空且类型不正确：{field}")


def bullet(values: list[str]) -> str:
    return "\n".join(f"- {value}" for value in values)


def private_pack_state() -> str:
    repository_root = Path(__file__).resolve().parents[4]
    private_pack = repository_root / ".ba-writing-private"
    if private_pack.is_dir():
        return "私有参考素材：已检测到用户自有素材包；请在本次任务中明确指定可用文件，勿自动扫描或引用。"
    return "私有参考素材：未安装（使用公开结构合同）"


def render_prompt(character: dict[str, Any], scene: dict[str, Any]) -> str:
    return f"""# 场景写作任务

## 角色卡
姓名：{character['name']}
身份：{character['identity']}
声音特征：
{bullet(character['voice'])}
关系信息：
{bullet(character['relationships'])}
写作边界：
{bullet(character['writing_boundaries'])}

## 场景卡
标题：{scene['title']}
地点：{scene['location']}
目标：{scene['objective']}
事件链：
{bullet(scene['event_chain'])}
篇幅参考：{scene['length_hint']}

## 公开写作结构合同
围绕一条可见事件链推进。先写现场，再写人物反应；对白接住眼前细节或上句落点，旁白不复述已呈现的结论。保留轻小说式可朗读的句子与人物选择，不将其写成聊天记录，也不让角色替读者解释潜台词。

{private_pack_state()}

## 输出要求
只输出正文。不要附带自评、打分、修改说明或“更自然”的泛化承诺。
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="从公开角色卡和场景卡组装写作 prompt")
    parser.add_argument("--character-card", required=True, type=Path)
    parser.add_argument("--scene-card", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        character = load_object(args.character_card, "角色卡")
        scene = load_object(args.scene_card, "场景卡")
        require_fields(character, CHARACTER_FIELDS, "角色卡")
        require_fields(scene, SCENE_FIELDS, "场景卡")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(render_prompt(character, scene), encoding="utf-8")
    except ValueError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
