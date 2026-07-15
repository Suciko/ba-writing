---
name: ba-character-card-ingest
description: 校验、清理和维护《蔚蓝档案》二创写作所用的用户自有人物卡 JSON。用于检查角色声音、关系、写作边界等字段是否完整，并在导入有权使用的资料后整理成可供 ba-writing 使用的结构时使用。
---

# 人物卡结构校验

本 Skill 只验证结构，不判断角色是否“写得像”、不从网络下载资料，也不提供任何现成人物卡或台词摘录。

```powershell
python .claude/skills/ba-character-card-ingest/scripts/validate_card.py path/to/character.json
```

## 最小字段

- `name`：角色在本项目中使用的名称。
- `identity`：身份、场合与稳定处境。
- `voice`：非空的声音特征列表。
- `relationships`：非空的关系边界列表。
- `writing_boundaries`：非空的禁止项或写作约束列表。

角色卡应写“可执行的观察”，例如说话时会先回应哪类细节、何时改口、不会越过什么关系边界；不要把整段可识别原文当成样本直接塞入卡中。人物声音是否成立，仍应由读者用匿名候选和具体句子标注来判断。
