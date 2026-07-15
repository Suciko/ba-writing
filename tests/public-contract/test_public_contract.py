import json
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]


def test_repository_scope() -> None:
    required = [
        ROOT / ".gitignore",
        ROOT / "LICENSE",
        ROOT / "NOTICE.md",
        ROOT / ".github" / "workflows" / "validate.yml",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    assert not missing, f"缺少公开仓库基础文件：{', '.join(missing)}"

    prohibited = [
        ROOT / ".ba-writing-private",
        ROOT / "candidates",
        ROOT / "references" / "raw",
    ]
    present = [str(path.relative_to(ROOT)) for path in prohibited if path.exists()]
    assert not present, f"公开仓库中存在私有路径：{', '.join(present)}"


def test_prompt_assembly_contract() -> None:
    with tempfile.TemporaryDirectory() as directory:
        fixture = Path(directory)
        character_card = fixture / "character.json"
        scene_card = fixture / "scene.json"
        output = fixture / "prompt.txt"
        character_card.write_text(
            json.dumps(
                {
                    "name": "雾岛澪",
                    "identity": "虚构学园的图书委员",
                    "voice": ["克制", "会先观察再回答"],
                    "relationships": ["与老师已相识一段时间"],
                    "writing_boundaries": ["不替读者解释潜台词"],
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        scene_card.write_text(
            json.dumps(
                {
                    "title": "归还借书证",
                    "objective": "借书证被雨水打湿后，两人一起处理它。",
                    "location": "图书馆门廊",
                    "event_chain": ["发现借书证", "处理水迹", "留下新的约定"],
                    "length_hint": "600 至 900 字",
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        command = [
            sys.executable,
            str(ROOT / ".claude" / "skills" / "ba-writing" / "scripts" / "assemble_prompt.py"),
            "--character-card",
            str(character_card),
            "--scene-card",
            str(scene_card),
            "--output",
            str(output),
        ]
        result = subprocess.run(
            command, capture_output=True, text=True, encoding="utf-8", errors="replace"
        )
        assert result.returncode == 0, result.stderr
        prompt = output.read_text(encoding="utf-8")
        assert "雾岛澪" in prompt
        assert "借书证被雨水打湿后" in prompt
        assert "公开写作结构合同" in prompt
        assert "私有参考素材：未安装（使用公开结构合同）" in prompt


def test_character_card_validation_contract() -> None:
    validator = (
        ROOT
        / ".claude"
        / "skills"
        / "ba-character-card-ingest"
        / "scripts"
        / "validate_card.py"
    )
    with tempfile.TemporaryDirectory() as directory:
        fixture = Path(directory)
        valid_card = fixture / "valid.json"
        invalid_card = fixture / "invalid.json"
        valid_card.write_text(
            json.dumps(
                {
                    "name": "雾岛澪",
                    "identity": "虚构学园的图书委员",
                    "voice": ["观察后再回答"],
                    "relationships": ["与老师相熟"],
                    "writing_boundaries": ["不替读者解释潜台词"],
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        invalid_card.write_text('{"name": "缺字段"}', encoding="utf-8")
        valid_result = subprocess.run(
            [sys.executable, str(validator), str(valid_card)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        invalid_result = subprocess.run(
            [sys.executable, str(validator), str(invalid_card)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        assert valid_result.returncode == 0, valid_result.stderr
        assert invalid_result.returncode != 0


def test_installation_and_verification_contract() -> None:
    for relative in ("README.md", "README_EN.md", "scripts/install.ps1", "scripts/verify-public.py"):
        assert (ROOT / relative).is_file(), f"缺少公开使用文件：{relative}"

    verification = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "verify-public.py"), "--without-contract"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    assert verification.returncode == 0, verification.stderr

    with tempfile.TemporaryDirectory() as directory:
        target = Path(directory) / "workspace"
        installer = ROOT / "scripts" / "install.ps1"
        install = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(installer),
                "-Target",
                str(target),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        assert install.returncode == 0, install.stderr
        assert (target / ".claude" / "skills" / "ba-writing" / "SKILL.md").is_file()
        second_install = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(installer),
                "-Target",
                str(target),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        assert second_install.returncode != 0


if __name__ == "__main__":
    test_repository_scope()
    test_prompt_assembly_contract()
    test_character_card_validation_contract()
    test_installation_and_verification_contract()
    print("PASS: public repository scope")
