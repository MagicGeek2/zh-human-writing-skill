#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Rule:
    rule_id: str
    label: str
    pattern: re.Pattern[str]
    advice: str


RULES = [
    Rule("BG001", "空泛时代背景", re.compile(r"随着.{0,18}(快速|飞速|迅猛|蓬勃)发展"), "删掉万能背景，直接写具体对象、时间、约束或事件。"),
    Rule("BG002", "背景套壳", re.compile(r"在.{0,18}(背景|浪潮|趋势)下"), "改成真实条件；如果没有条件信息，删除这句铺垫。"),
    Rule("MAG001", "宏大意义拔高", re.compile(r"具有.{0,12}重要意义|发挥.{0,12}重要作用"), "写清楚影响对象、范围和限制，避免只给意义判断。"),
    Rule("MAG002", "高质量发展套话", re.compile(r"高质量发展|迈上新台阶|注入新动能"), "改成可观察的动作或结果。"),
    Rule("PR001", "宣传稿动词堆叠", re.compile(r"赋能|助力|打造|构建|闭环|生态|抓手|底座|标杆"), "保留必要术语，但补出谁做什么、怎么完成、如何验证。"),
    Rule("ORG001", "机械总分总", re.compile(r"首先|其次|最后|总而言之|综上所述"), "检查这些连接词是否真的表达顺序或因果；纯过渡可以删除。"),
    Rule("SRC001", "模糊归因", re.compile(r"有研究表明|业内人士认为|相关专家指出|不少用户反馈|实践证明"), "给出具体来源；没有来源时改成作者判断或删除。"),
    Rule("TR001", "翻译腔", re.compile(r"让我们深入探讨|这标志着|关键组成部分|关于.{0,12}的问题"), "改成自然中文语序，减少套壳名词。"),
    Rule("BOT001", "聊天机器人残留", re.compile(r"当然可以|以下是|希望.{0,8}帮到你|如果你需要"), "删除对话残留，直接给正文。"),
    Rule("MD001", "Markdown 强调残留", re.compile(r"^\s*(✅|🚀|💡|\*\*)", re.MULTILINE), "只有社媒或明确要求时保留符号化表达。"),
]


def audit_text(text: str) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    for line_number, line in enumerate(text.splitlines() or [text], start=1):
        for rule in RULES:
            for match in rule.pattern.finditer(line):
                findings.append(
                    {
                        "rule_id": rule.rule_id,
                        "label": rule.label,
                        "line": line_number,
                        "start": match.start() + 1,
                        "matched": match.group(0),
                        "advice": rule.advice,
                    }
                )
    return findings


def read_input(path: str | None) -> str:
    if path:
        return Path(path).read_text(encoding="utf-8")
    return sys.stdin.read()


def print_text_report(findings: list[dict[str, object]]) -> None:
    if not findings:
        print("未发现高频规则命中，不代表没有 AI 味；仍需按体裁、事实和语气做人工审稿。")
        return

    for finding in findings:
        print(
            f"{finding['rule_id']} {finding['label']} "
            f"line {finding['line']}: {finding['matched']} -> {finding['advice']}"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit common Chinese AI-flavored writing signals.")
    parser.add_argument("path", nargs="?", help="Text file to audit. Reads stdin when omitted.")
    parser.add_argument("--json", action="store_true", help="Print JSON output.")
    args = parser.parse_args()

    text = read_input(args.path)
    findings = audit_text(text)
    if args.json:
        print(
            json.dumps(
                {"summary": {"finding_count": len(findings)}, "findings": findings},
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print_text_report(findings)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
