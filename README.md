# ba-writing

面向《蔚蓝档案》二创的中文写作 Skill 框架：使用你自己维护的角色卡与场景卡，组装主线、羁绊、日常与轻喜剧场景的写作提示词，并用人工 A/B 双盲保留最终判断权。

> 本仓库是非官方工具，与《蔚蓝档案》及其权利人无隶属或授权关系。完整说明见 [NOTICE.md](NOTICE.md)。

## 这个公开版包含什么

- `ba-writing`：角色卡 + 场景卡的可复现 prompt 组装器。
- `ba-character-card-ingest`：人物卡的结构校验器。
- `ba-official-blind-benchmark`：人工匿名 A/B 评审协议。
- 合成示例、离线验证、安装脚本与 GitHub Actions。

它**不包含**官方剧情、第三方二创原文、逐句参考样本、现成人物卡、生成候选、盲测答案、评审记录或任何特定模型渠道配置。维护者私下验证过的配置依赖未公开的、经人工评审的素材；公开框架不承诺复现该风格效果。

## 安装

将公开 Skill 安装到另一个工作区：

```powershell
git clone git@github.com:Suciko/ba-writing.git
cd ba-writing
.\scripts\install.ps1 -Target D:\你的写作工作区
```

如果目标已经有 `.claude\skills`，安装器会停止，防止误覆盖。确认需要替换公开 Skill 时再使用 `-Force`。

## 最小使用方式

1. 复制 `examples/character-card.template.json` 和 `examples/scene-card.template.json`，填写你有权使用的项目资料。
2. 先校验人物卡：

   ```powershell
   python .claude/skills/ba-character-card-ingest/scripts/validate_card.py .\my-character.json
   ```

3. 组装 prompt：

   ```powershell
   python .claude/skills/ba-writing/scripts/assemble_prompt.py `
     --character-card .\my-character.json `
     --scene-card .\my-scene.json `
     --output .\assembled_prompt.txt
   ```

4. 将 `assembled_prompt.txt` 与对应角色卡交给你的写作模型。正文完成后，依据 `ba-official-blind-benchmark` 的协议把同场景候选匿名化，交给读者评审。

## 私有素材

可以在项目根目录建立 `.ba-writing-private/` 保存你拥有权利的角色资料、参考索引或其他素材。该目录默认被 Git 忽略；公开脚本不会自动扫描、读取或上传它。每次使用时，由你明确指定哪些文件可以进入当前上下文。

## 验证与贡献

```powershell
python .\scripts\verify-public.py
```

验证只使用合成材料，不调用写作模型、不访问外部语料，也不做 AI 文风自评。贡献规范见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

本仓库的原创代码与文档按 [MIT License](LICENSE) 发布。使用者导入的文本、角色卡、图片和生成内容不受此许可证自动覆盖。
