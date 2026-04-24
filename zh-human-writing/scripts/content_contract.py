#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


ENTRY_RE = re.compile(r"^###\s+([PGEV])(\d{2})\b")
FIELD_RE = re.compile(r"^\*\*(.+?)\*\*")

EXPECTED_PATTERNS = [
    "P01 随着式开场",
    "P02 近年来关注式",
    "P03 大环境背景式",
    "P04 技术浪潮式",
    "P05 普遍挑战式",
    "P06 发展趋势式",
    "P07 重要意义式",
    "P08 作用越来越重要式",
    "P09 新机遇式",
    "P10 高质量发展式",
    "P11 里程碑式",
    "P12 价值升华式",
    "P13 赋能助力式",
    "P14 打造构建式",
    "P15 抓手底座式",
    "P16 闭环生态式",
    "P17 标杆样板式",
    "P18 融合协同式",
    "P19 首先其次最后式",
    "P20 一方面另一方面式",
    "P21 总而言之式",
    "P22 三点式收益",
    "P23 段落等长式",
    "P24 标题套娃式",
    "P25 有研究表明式",
    "P26 专家指出式",
    "P27 用户反馈式",
    "P28 实践证明式",
    "P29 普遍共识式",
    "P30 数据支撑缺席式",
    "P31 无主语摘要式",
    "P32 两面都说式",
    "P33 过度稳妥式",
    "P34 没有个人判断式",
    "P35 优缺点清单式",
    "P36 情绪完全消失式",
    "P37 关于式套壳",
    "P38 让我们深入探讨式",
    "P39 关键组成部分式",
    "P40 标志着重要一步式",
    "P41 无缝体验式",
    "P42 解锁潜力式",
    "P43 Chatbot 残留：当然可以",
    "P44 Chatbot 残留：以下是",
    "P45 Chatbot 残留：希望能帮到你",
    "P46 Chatbot 残留：如果你需要我还可以",
    "P47 Markdown 残留：粗体标题堆叠",
    "P48 Markdown 残留：Emoji 和符号化口吻滥用",
]

EXPECTED_GENRES = [
    "G01 技术说明",
    "G02 项目汇报",
    "G03 现场口播",
    "G04 公众号 / 随笔",
    "G05 邮件 / 通知",
    "G06 学术段落",
    "G07 产品文案",
]

EXPECTED_EXAMPLES = [
    "E01 技术说明：删掉万能背景",
    "E02 技术说明：保留限制条件",
    "E03 项目汇报：从成果堆叠改成进展和风险",
    "E04 项目汇报：把宣传口吻改成具体动作",
    "E05 现场口播：从书面总结改成可说出口",
    "E06 现场口播：保留停顿和短句",
    "E07 公众号 / 随笔：保留判断但去掉鸡汤",
    "E08 公众号 / 随笔：不编造个人经历",
    "E09 邮件 / 通知：先给动作",
    "E10 邮件 / 通知：压掉公文腔",
    "E11 学术段落：严谨但不模板化",
    "E12 学术段落：处理模糊归因",
    "E13 产品文案：从愿景口号到使用场景",
    "E14 产品文案：保留卖点和限制",
]

EXPECTED_EVAL_GENRES = (
    ["技术说明"] * 4
    + ["项目汇报"] * 4
    + ["现场口播"] * 4
    + ["公众号 / 随笔"] * 4
    + ["邮件 / 通知"] * 4
    + ["学术段落"] * 4
    + ["产品文案"] * 4
)

REQUIRED_FIELDS = {
    "P": ["触发信号", "为什么像 AI", "误伤风险", "改写原则", "Before", "After", "适用体裁"],
    "G": ["应该像什么", "常见 AI 味", "允许第一人称吗", "信息密度", "改写动作", "Before", "After", "不要越过的边界"],
    "E": ["任务", "Before", "After", "改动说明"],
    "V": ["输入文本", "目标体裁", "主要问题", "期望改写方向", "不允许改动的信息", "拒收条件"],
}

CONTRACTS = {
    "patterns": {
        "path": Path("references/patterns-zh.md"),
        "prefix": "P",
        "required": 48,
    },
    "genres": {
        "path": Path("references/genre-guides-zh.md"),
        "prefix": "G",
        "required": 7,
    },
    "examples": {
        "path": Path("references/examples-zh.md"),
        "prefix": "E",
        "required": 14,
    },
    "eval_cases": {
        "path": Path("tests/eval_cases.md"),
        "prefix": "V",
        "required": 28,
    },
}


def parse_entries(path: Path) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        match = ENTRY_RE.match(line)
        if match:
            if current:
                entries.append(current)
            current = {
                "prefix": match.group(1),
                "number": int(match.group(2)),
                "key": f"{match.group(1)}{match.group(2)}",
                "title": line.removeprefix("### ").strip(),
                "body": [],
            }
            continue
        if current is not None:
            current["body"].append(line)
    if current:
        entries.append(current)
    return entries


def section_fields(entry: dict[str, Any]) -> set[str]:
    fields: set[str] = set()
    for line in entry["body"]:
        stripped = line.strip()
        match = FIELD_RE.match(stripped)
        if match:
            fields.add(match.group(1).rstrip("：:"))
            continue
        if stripped.startswith("- "):
            label = stripped[2:].split("：", 1)[0].split(":", 1)[0]
            if label in REQUIRED_FIELDS.get(entry["prefix"], []):
                fields.add(label)
    return fields


def analyze_markdown_file(path: Path) -> dict[str, int]:
    counts = {"P": 0, "G": 0, "E": 0, "V": 0}
    for entry in parse_entries(path):
        counts[entry["prefix"]] += 1
    return counts


def validate_sequence(entries: list[dict[str, Any]], prefix: str) -> list[str]:
    expected = list(range(1, len(entries) + 1))
    actual = [entry["number"] for entry in entries if entry["prefix"] == prefix]
    return [] if actual == expected else [f"{prefix} numbering is {actual}, expected {expected}"]


def validate_required_fields(entries: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    for entry in entries:
        required = set(REQUIRED_FIELDS.get(entry["prefix"], []))
        missing = sorted(required - section_fields(entry))
        if missing:
            errors.append(f"{entry['key']} missing fields: {', '.join(missing)}")
    return errors


def validate_expected_titles(entries: list[dict[str, Any]], expected_titles: list[str]) -> list[str]:
    actual = [entry["title"] for entry in entries]
    errors: list[str] = []
    for index, expected in enumerate(expected_titles):
        if index >= len(actual):
            errors.append(f"missing expected title {expected}")
        elif expected not in actual[index]:
            errors.append(f"title {index + 1} is {actual[index]!r}, expected to contain {expected!r}")
    return errors


def validate_eval_genres(entries: list[dict[str, Any]]) -> list[str]:
    actual: list[str] = []
    for entry in entries:
        genre = ""
        for line in entry["body"]:
            if line.startswith("**目标体裁**"):
                genre = line.split("：", 1)[-1].strip()
                break
        actual.append(genre)
    return [] if actual == EXPECTED_EVAL_GENRES else [f"eval genre distribution is {actual}, expected {EXPECTED_EVAL_GENRES}"]


def validate_all(skill_dir: Path) -> dict[str, Any]:
    report: dict[str, Any] = {"ok": True}
    for name, contract in CONTRACTS.items():
        path = skill_dir / contract["path"]
        entries = parse_entries(path) if path.exists() else []
        counts = analyze_markdown_file(path) if path.exists() else {"P": 0, "G": 0, "E": 0, "V": 0}
        actual = counts[contract["prefix"]]
        required = contract["required"]
        errors = []
        errors.extend(validate_sequence(entries, contract["prefix"]))
        errors.extend(validate_required_fields(entries))
        if name == "patterns":
            errors.extend(validate_expected_titles(entries, EXPECTED_PATTERNS))
        if name == "genres":
            errors.extend(validate_expected_titles(entries, EXPECTED_GENRES))
        if name == "examples":
            errors.extend(validate_expected_titles(entries, EXPECTED_EXAMPLES))
        if name == "eval_cases":
            errors.extend(validate_eval_genres(entries))
        ok = actual >= required and not errors
        report[name] = {
            "path": str(contract["path"]),
            "prefix": contract["prefix"],
            "actual": actual,
            "required": required,
            "ok": ok,
            "errors": errors,
        }
        report["ok"] = report["ok"] and ok
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate zh-human-writing Markdown content contracts.")
    parser.add_argument(
        "skill_dir",
        nargs="?",
        default="zh-human-writing",
        help="Path to the skill directory.",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON report.")
    args = parser.parse_args()

    report = validate_all(Path(args.skill_dir))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for name, item in report.items():
            if name == "ok":
                continue
            status = "PASS" if item["ok"] else "FAIL"
            print(f"{status} {name}: {item['actual']}/{item['required']} entries in {item['path']}")
            for error in item["errors"]:
                print(f"  - {error}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
