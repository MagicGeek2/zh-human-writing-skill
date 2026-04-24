import importlib.util
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "zh-human-writing" / "scripts" / "audit_text.py"
SPEC = importlib.util.spec_from_file_location("zh_human_writing_audit", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = module
assert SPEC.loader is not None
SPEC.loader.exec_module(module)


def test_audit_text_finds_common_chinese_ai_flavor_patterns():
    text = "随着大模型技术的快速发展，智能体在企业数字化转型中发挥着重要作用。"
    findings = module.audit_text(text)

    labels = {finding["rule_id"] for finding in findings}

    assert "BG001" in labels
    assert "MAG001" in labels


def test_audit_text_reports_line_numbers_and_advice():
    text = "第一行没有问题。\n当然可以！以下是优化后的版本。"
    findings = module.audit_text(text)

    assert findings[0]["line"] == 2
    assert findings[0]["matched"]
    assert "删除" in findings[0]["advice"] or "改成" in findings[0]["advice"]


def test_cli_json_output_from_stdin():
    completed = subprocess.run(
        [sys.executable, str(SCRIPT), "--json"],
        input="综上所述，这一方案具有重要意义。",
        text=True,
        capture_output=True,
        check=True,
    )

    payload = json.loads(completed.stdout)

    assert payload["summary"]["finding_count"] >= 2
    assert payload["findings"][0]["rule_id"]


def test_cli_reads_text_from_file_path(tmp_path):
    source = tmp_path / "sample.txt"
    source.write_text("当然可以！以下是优化后的版本。", encoding="utf-8")

    completed = subprocess.run(
        [sys.executable, str(SCRIPT), str(source), "--json"],
        text=True,
        capture_output=True,
        check=True,
    )

    payload = json.loads(completed.stdout)

    assert payload["summary"]["finding_count"] == 2
    assert {finding["matched"] for finding in payload["findings"]} == {"当然可以", "以下是"}


def test_cli_no_hit_message_is_not_a_false_guarantee():
    completed = subprocess.run(
        [sys.executable, str(SCRIPT)],
        input="今天先把脚本接上，跑一遍样例，再看哪里写得别扭。",
        text=True,
        capture_output=True,
        check=True,
    )

    assert "未发现高频规则命中" in completed.stdout
    assert "不代表没有 AI 味" in completed.stdout
