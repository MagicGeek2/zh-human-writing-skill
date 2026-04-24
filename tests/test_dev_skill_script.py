import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "dev-skill.sh"


def run_dev_skill(*args: str, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", str(SCRIPT), *args],
        cwd=ROOT,
        input=input_text,
        text=True,
        capture_output=True,
        check=False,
    )


def test_print_prompt_uses_repo_skill_sources_without_installing():
    result = run_dev_skill("--print-prompt", "--prompt", "改写：随着技术快速发展。")

    assert result.returncode == 0, result.stderr
    assert "你正在以开发态使用本仓库里的 zh-human-writing skill" in result.stdout
    assert '<skill path="zh-human-writing/SKILL.md">' in result.stdout
    assert '<reference path="zh-human-writing/references/patterns-zh.md">' in result.stdout
    assert "不要把这个 skill 用作规避 AI 检测的工具" in result.stdout
    assert "P48 Markdown 残留：Emoji 和符号化口吻滥用" in result.stdout
    assert "E14 产品文案：保留卖点和限制" in result.stdout
    assert "<user_task>" in result.stdout
    assert "改写：随着技术快速发展。" in result.stdout
    assert "install-local.sh" not in result.stdout


def test_print_prompt_can_read_user_task_from_stdin():
    result = run_dev_skill("--print-prompt", input_text="审稿：打造全流程闭环。")

    assert result.returncode == 0, result.stderr
    assert "审稿：打造全流程闭环。" in result.stdout
    assert "CODEX_HOME" not in result.stdout


def test_help_explains_developer_mode_has_no_install_side_effect():
    result = run_dev_skill("--help")

    assert result.returncode == 0
    assert "开发态" in result.stdout
    assert "不安装" in result.stdout
    assert "--print-prompt" in result.stdout
