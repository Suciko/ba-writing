---
name: ba-writing
description: 面向《蔚蓝档案》中文二创的场景写作框架。用于依据用户自有、权利清晰的角色卡和场景卡组装主线、羁绊、日常或轻喜剧的写作提示词；需要保持角色声音、关系边界、游戏脚本与轻小说叙述节奏时使用。
---

# BA Writing（公开框架）

使用前读取角色卡、场景卡与 `knowledge/public-writing-contract.md`。角色卡由使用者自行维护；不得把无权公开的原文、逐句样本或现成人物卡加入此仓库。

## 组装提示词

```powershell
python .claude/skills/ba-writing/scripts/assemble_prompt.py `
  --character-card examples/character-card.template.json `
  --scene-card examples/scene-card.template.json `
  --output assembled_prompt.txt
```

公开版只负责结构、边界与可复现的组装。若使用者在仓库根目录建立已忽略的 `.ba-writing-private/`，可自行在运行时提供拥有使用权的补充材料；公开脚本不会自动扫描、读取或发布其中的内容。

## 生成边界

- 先写眼前发生的事，再让人物对该细节作出反应。
- 让对白保有作品化的节奏和可读的句子，不把它降格为聊天记录。
- 不用角色替读者解释潜台词；以动作、道具、错位接话和结尾处理留出阅读空间。
- 不把模型自评当作质量结论。成稿是否有效，由读者的匿名盲评和具体标注决定。

生成正文时再读取 `agents/writer.md`，只输出正文，不附带自我评价、打分或修订说明。
