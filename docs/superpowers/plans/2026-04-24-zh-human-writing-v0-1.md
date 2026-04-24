# zh-human-writing v0.1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Build `zh-human-writing` into a usable Chinese human-style writing Agent Skill with a compact entrypoint, deep reference material, a lightweight audit script, testable content contracts, and local Codex installation verification.

**Architecture:** Keep `SKILL.md` short and decision-oriented. Put detailed writing rules in `zh-human-writing/references/`, executable checks in `zh-human-writing/scripts/`, regression tests in `tests/`, and human-facing project guidance in `README.md`. Treat the skill as a portable Agent Skill first, with Codex local install as the first verified runtime.

**Tech Stack:** Agent Skills Markdown, Python 3 standard library, `uv`, `pytest`, Markdown reference files.

---

## Current State

- `zh-human-writing/SKILL.md` is now a compact runtime entrypoint with safety boundary, task routing, reference selection, output formats, and final checks.
- `zh-human-writing/references/*.md` now contain the v0.1 pattern library, genre guide, voice calibration guide, and examples.
- `zh-human-writing/scripts/audit_text.py` and `zh-human-writing/scripts/content_contract.py` are implemented and covered by tests.
- `zh-human-writing/tests/eval_cases.md` now contains 28 cases across 7 target genres.
- `pyproject.toml` and `uv.lock` standardize Python verification through `uv`.
- `README.md` documents install, verification, safety boundary, and maintenance rules.
- `docs/feasibility-and-execution-plan.md` remains the research rationale; this plan is the execution log for v0.1.

## File Responsibility Map

### Skill Runtime Files

- `zh-human-writing/SKILL.md`
  - Responsibility: trigger conditions, safety boundary, task routing, reference selection, output formats, final self-review loop.
  - Target size: under 220 lines.
  - Should not duplicate the full pattern library.

- `zh-human-writing/references/patterns-zh.md`
  - Responsibility: Chinese AI-flavored writing pattern library.
  - Target v0.1: 48 complete pattern entries across 8 categories.
  - Each entry must include trigger signals, why it is a problem, false-positive risk, rewrite move, before/after, and applicable genres.

- `zh-human-writing/references/genre-guides-zh.md`
  - Responsibility: genre-specific writing boundaries.
  - Target v0.1: 7 genre guides: technical explanation, project report, live spoken script, public article/essay, email/notice, academic paragraph, product copy.

- `zh-human-writing/references/voice-calibration-zh.md`
  - Responsibility: user-owned voice calibration method.
  - Target v0.1: sample intake rules, observable dimensions, transferable traits, prohibited imitation boundaries, output checklist.

- `zh-human-writing/references/examples-zh.md`
  - Responsibility: full before/after examples that agents can copy as style anchors.
  - Target v0.1: 14 complete examples, 2 per genre.

- `zh-human-writing/tests/eval_cases.md`
  - Responsibility: evaluation dataset for manual and agent-based regression checks.
  - Target v0.1: 28 cases, 4 per genre, each with immutable facts and rejection conditions.

### Script And Verification Files

- `pyproject.toml`
  - Responsibility: define the repo as a tiny Python project managed by `uv`, with test dependencies and pytest defaults.

- `zh-human-writing/scripts/audit_text.py`
  - Responsibility: lightweight static audit for common Chinese AI-flavored signals.
  - Must read from stdin or a file path.
  - Must output rule id, label, matched text, line number, and rewrite advice.
  - Must explicitly say no-hit output is not a final human-writing guarantee.

- `zh-human-writing/scripts/content_contract.py`
  - Responsibility: validate that Markdown reference files meet count and structure contracts.
  - Must avoid judging writing quality; it only checks structure and minimum coverage.

- `tests/test_skill_metadata.py`
  - Responsibility: verify skill discovery metadata and repo hygiene.

- `tests/test_audit_text.py`
  - Responsibility: verify audit rules, stdin/file input, JSON output, and no-hit behavior.

- `tests/test_content_contract.py`
  - Responsibility: verify structural counts in pattern, genre, examples, and eval Markdown files.

- `scripts/install-local.sh`
  - Responsibility: copy the skill folder into the active Codex skills directory using `CODEX_HOME`, without hardcoded machine paths.

### Project Documentation

- `README.md`
  - Responsibility: concise user/developer entrypoint: what the skill does, install path, verification commands, update workflow, and safety boundary.

- `docs/feasibility-and-execution-plan.md`
  - Responsibility: keep as research rationale. Update only if the implemented architecture changes materially from the report.

- `docs/superpowers/plans/2026-04-24-zh-human-writing-v0-1.md`
  - Responsibility: active implementation plan. Keep checkboxes current during execution. Delete only after every task is complete, verification passes, documentation is synchronized, and no residual actions remain.

## Suggested Subagent Split

Use subagents only if execution happens in a session where parallel work is useful. The clean split is:

- Worker A: `zh-human-writing/scripts/`, `tests/test_audit_text.py`, `tests/test_content_contract.py`.
- Worker B: `zh-human-writing/references/patterns-zh.md`.
- Worker C: `zh-human-writing/references/genre-guides-zh.md` and `zh-human-writing/references/voice-calibration-zh.md`.
- Worker D: `zh-human-writing/references/examples-zh.md` and `zh-human-writing/tests/eval_cases.md`.
- Main agent: `SKILL.md`, `README.md`, integration review, install verification, final docs sync.

Do not run two writers on the same Markdown file. The content files are easy to merge conceptually but painful to merge line-by-line.

## Global Quality Rules

- Write all human-facing docs in Simplified Chinese.
- Do not position the skill as AI detector evasion.
- Do not add fabricated facts, statistics, experiences, sources, user preferences, or identity details to examples.
- Do not treat single words as absolute banned words. Every rule needs a false-positive warning.
- Keep Chinese examples natural and specific without becoming short-video style, officialese, or over-personalized.
- Avoid hardcoded local absolute paths in docs, tests, scripts, examples, and commit messages.
- Use `uv run ...` for Python verification.
- After any Playwright use in later work, remove `.playwright-cli` artifacts before closing the task. This plan does not require Playwright unless a browser-based docs preview is introduced later.

---

## Task 1: Establish Python Verification Harness

**Files:**
- Create: `pyproject.toml`
- Create: `tests/test_skill_metadata.py`
- Modify: `.gitignore`

- [x] **Step 1: Create `pyproject.toml`**

Add this exact project configuration:

```toml
[project]
name = "zh-human-writing-skill"
version = "0.1.0"
description = "Chinese human-style writing Agent Skill"
requires-python = ">=3.11"
dependencies = []

[dependency-groups]
dev = [
    "pytest>=8.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
addopts = "-q"
```

- [x] **Step 2: Create metadata and hygiene tests**

Create `tests/test_skill_metadata.py`:

```python
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "zh-human-writing"
SKILL_FILE = SKILL_DIR / "SKILL.md"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_skill_frontmatter_matches_directory_name():
    text = read_text(SKILL_FILE)
    assert text.startswith("---\n")
    frontmatter = text.split("---", 2)[1]
    assert "name: zh-human-writing" in frontmatter
    assert "description:" in frontmatter
    assert "AI味" in frontmatter
    assert "中文写作" in frontmatter


def test_required_reference_files_are_one_hop_from_skill_entrypoint():
    text = read_text(SKILL_FILE)
    required = [
        "references/patterns-zh.md",
        "references/genre-guides-zh.md",
        "references/voice-calibration-zh.md",
        "references/examples-zh.md",
    ]
    for relative_path in required:
        assert (SKILL_DIR / relative_path).exists()
        assert relative_path in text


def test_repo_files_do_not_contain_machine_specific_paths():
    checked_suffixes = {".md", ".py", ".toml", ".sh"}
    forbidden_fragments = [
        "/" + "Users/",
        "/" + "var/folders/",
        "/" + "tmp/",
        "\\" + "Users\\",
    ]
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or path.is_dir() or path.suffix not in checked_suffixes:
            continue
        text = read_text(path)
        for fragment in forbidden_fragments:
            assert fragment not in text, f"{path} contains {fragment}"
```

- [x] **Step 3: Update `.gitignore`**

Append these entries:

```gitignore
.pytest_cache/
.ruff_cache/
```

- [x] **Step 4: Run baseline tests**

Run:

```bash
uv run pytest tests/test_skill_metadata.py
```

Expected:

```text
3 passed
```

- [x] **Step 5: Commit harness**

Run:

```bash
git add pyproject.toml .gitignore tests/test_skill_metadata.py
git commit -m "test: add skill metadata verification"
```

Expected: one commit containing only the harness files.

---

## Task 2: Add Content Contract Checker

**Files:**
- Create: `zh-human-writing/scripts/content_contract.py`
- Create: `tests/test_content_contract.py`

- [x] **Step 1: Write failing tests for Markdown structure**

Create `tests/test_content_contract.py`:

```python
import importlib.util
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "zh-human-writing" / "scripts" / "content_contract.py"
SPEC = importlib.util.spec_from_file_location("zh_human_writing_contract", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = module
assert SPEC.loader is not None
SPEC.loader.exec_module(module)

analyze_markdown_file = module.analyze_markdown_file
validate_all = module.validate_all


def write_entries(path: Path, prefix: str, count: int) -> None:
    lines = ["# Generated fixture"]
    for index in range(1, count + 1):
        lines.append(f"### {prefix}{index:02d} fixture entry")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def write_skill_fixture(skill_dir: Path, *, patterns: int, genres: int, examples: int, eval_cases: int) -> None:
    write_entries(skill_dir / "references" / "patterns-zh.md", "P", patterns)
    write_entries(skill_dir / "references" / "genre-guides-zh.md", "G", genres)
    write_entries(skill_dir / "references" / "examples-zh.md", "E", examples)
    write_entries(skill_dir / "tests" / "eval_cases.md", "V", eval_cases)


def test_analyze_markdown_file_counts_required_entry_prefixes(tmp_path):
    path = tmp_path / "patterns.md"
    path.write_text(
        "\n".join(
            [
                "# Patterns",
                "### P01 空泛时代背景",
                "### P02 宏大意义拔高",
                "### G01 技术说明",
                "### E01 技术说明：改掉万能背景",
            ]
        ),
        encoding="utf-8",
    )

    report = analyze_markdown_file(path)

    assert report["P"] == 2
    assert report["G"] == 1
    assert report["E"] == 1


def test_validate_all_reports_missing_contracts_for_incomplete_fixture(tmp_path):
    skill_dir = tmp_path / "skill"
    write_skill_fixture(skill_dir, patterns=2, genres=1, examples=1, eval_cases=1)

    report = validate_all(skill_dir)

    assert report["patterns"]["required"] == 48
    assert report["genres"]["required"] == 7
    assert report["examples"]["required"] == 14
    assert report["eval_cases"]["required"] == 28
    assert report["ok"] is False


def test_validate_all_accepts_minimum_contract_counts(tmp_path):
    skill_dir = tmp_path / "skill"
    write_skill_fixture(skill_dir, patterns=48, genres=7, examples=14, eval_cases=28)

    report = validate_all(skill_dir)

    assert report["ok"] is True
    assert report["patterns"]["actual"] == 48
```

- [x] **Step 2: Run tests to verify failure**

Run:

```bash
uv run pytest tests/test_content_contract.py
```

Expected:

```text
ModuleNotFoundError or FileNotFoundError
```

The failure confirms the checker is not implemented yet.

- [x] **Step 3: Implement `content_contract.py`**

Create `zh-human-writing/scripts/content_contract.py`:

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


ENTRY_RE = re.compile(r"^###\s+([PGEV])(\d{2})\b")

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


def analyze_markdown_file(path: Path) -> dict[str, int]:
    counts = {"P": 0, "G": 0, "E": 0, "V": 0}
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        match = ENTRY_RE.match(line)
        if match:
            counts[match.group(1)] += 1
    return counts


def validate_all(skill_dir: Path) -> dict[str, Any]:
    report: dict[str, Any] = {"ok": True}
    for name, contract in CONTRACTS.items():
        path = skill_dir / contract["path"]
        counts = analyze_markdown_file(path) if path.exists() else {"P": 0, "G": 0, "E": 0, "V": 0}
        actual = counts[contract["prefix"]]
        required = contract["required"]
        ok = actual >= required
        report[name] = {
            "path": str(contract["path"]),
            "prefix": contract["prefix"],
            "actual": actual,
            "required": required,
            "ok": ok,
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
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

- [x] **Step 4: Run checker tests**

Run:

```bash
uv run pytest tests/test_content_contract.py
```

Expected:

```text
3 passed
```

- [x] **Step 5: Run the checker against current content**

Run:

```bash
uv run python zh-human-writing/scripts/content_contract.py
```

Expected for this moment:

```text
FAIL patterns: 0/48 entries in references/patterns-zh.md
FAIL genres: 0/7 entries in references/genre-guides-zh.md
FAIL examples: 0/14 entries in references/examples-zh.md
FAIL eval_cases: 0/28 entries in tests/eval_cases.md
```

- [x] **Step 6: Commit content checker**

Run:

```bash
git add zh-human-writing/scripts/content_contract.py tests/test_content_contract.py
git commit -m "test: add content contract checker"
```

---

## Task 3: Implement Lightweight Chinese AI-Flavor Audit Script

**Files:**
- Create: `zh-human-writing/scripts/audit_text.py`
- Create: `tests/test_audit_text.py`

- [x] **Step 1: Write failing tests**

Create `tests/test_audit_text.py`:

```python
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
```

- [x] **Step 2: Run tests to verify failure**

Run:

```bash
uv run pytest tests/test_audit_text.py
```

Expected:

```text
FileNotFoundError
```

- [x] **Step 3: Implement audit script**

Create `zh-human-writing/scripts/audit_text.py`:

```python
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
```

- [x] **Step 4: Run audit tests**

Run:

```bash
uv run pytest tests/test_audit_text.py
```

Expected:

```text
4 passed
```

- [x] **Step 5: Manually smoke test stdin mode**

Run:

```bash
printf '随着技术的快速发展，这一方案具有重要意义。' | uv run python zh-human-writing/scripts/audit_text.py
```

Expected includes:

```text
BG001 空泛时代背景
MAG001 宏大意义拔高
```

- [x] **Step 6: Commit audit script**

Run:

```bash
git add zh-human-writing/scripts/audit_text.py tests/test_audit_text.py
git commit -m "feat: add Chinese writing audit script"
```

---

## Task 4: Rewrite `SKILL.md` As A Compact Runtime Entry

**Files:**
- Modify: `zh-human-writing/SKILL.md`
- Modify: `tests/test_skill_metadata.py`

- [x] **Step 1: Add tests for safety and routing language**

Extend `tests/test_skill_metadata.py` with:

```python
def test_skill_entrypoint_contains_runtime_contracts():
    text = read_text(SKILL_FILE)
    required_phrases = [
        "不要把这个 skill 用作规避 AI 检测的工具",
        "任务类型",
        "体裁",
        "读取参考",
        "二次审稿",
        "最终稿",
    ]
    for phrase in required_phrases:
        assert phrase in text


def test_skill_entrypoint_stays_compact():
    line_count = len(read_text(SKILL_FILE).splitlines())
    assert line_count <= 220
```

- [x] **Step 2: Run tests before editing**

Run:

```bash
uv run pytest tests/test_skill_metadata.py
```

Expected: current file may pass some checks and fail any new wording check that is not yet present.

- [x] **Step 3: Replace `SKILL.md` body**

Keep the existing frontmatter values. Rewrite the body with these sections:

```markdown
# 中文人味写作

## 使用边界

用于中文写作、改写和审稿。目标是让表达更自然、具体、有取舍，并符合当前体裁。

不要把这个 skill 用作规避 AI 检测的工具。不要为了“像人”而编造经历、数据、采访对象、用户反馈、研究来源或作者身份。

## 任务类型

- 从头写：先确认目标读者、体裁、事实材料、长度和不能越过的边界。
- 改写已有文本：保留事实和意图，优先处理空泛铺垫、模板结构和体裁错位。
- 审稿打分：先列问题，再给修改方向；用户要求时再出重写稿。
- 文风校准：只使用用户本人提供或明确授权的样本，只校准表达习惯。

## 体裁分流

先判断文本属于哪一类，再读取对应参考：

- 技术说明：读 `references/genre-guides-zh.md` 的技术说明部分。
- 项目汇报：读项目汇报部分，保留进展、取舍、风险和下一步。
- 现场口播：读现场口播部分，控制句长，允许停顿和短句。
- 公众号 / 随笔：读公众号 / 随笔部分，允许判断，但不能假装有经历。
- 邮件 / 通知：读邮件 / 通知部分，优先清楚、得体、可执行。
- 学术段落：读学术段落部分，保留严谨和来源边界。
- 产品文案：读产品文案部分，少喊口号，多写对象、场景和限制。

## 读取参考

- 常见 AI 味模式：`references/patterns-zh.md`
- 体裁边界：`references/genre-guides-zh.md`
- 用户文风校准：`references/voice-calibration-zh.md`
- 完整改写样例：`references/examples-zh.md`

只读取本次任务需要的参考段落。不要把所有参考内容一次性塞进回答。

## 改写流程

1. 摘出必须保留的信息：事实、数字、观点、称谓、时间、限制。
2. 标出主要问题：空泛背景、意义拔高、宣传腔、公文腔、机械结构、模糊归因、翻译腔、聊天残留。
3. 按体裁决定语气：专业、口语、克制、正式或有个人判断。
4. 删除无信息量铺垫，用具体动作、对象、范围、证据和取舍替代空泛判断。
5. 做二次审稿：哪里还太顺、太满、太像总结材料；哪里缺来源；哪里像编出来的经历。
6. 输出最终稿；用户需要时，再附主要改动说明。

## 输出格式

默认只输出最终稿。

用户要求解释时，使用：

```markdown
## 最终稿

[正文]

## 主要改动

- [改动 1]
- [改动 2]
- [改动 3]
```

审稿任务使用：

```markdown
## 问题

- [问题 1：证据和影响]
- [问题 2：证据和影响]

## 修改方向

- [方向 1]
- [方向 2]
```

## 最后检查

- 有没有编造事实、数据、经历或来源。
- 有没有保留用户要求保留的信息。
- 有没有把所有体裁都改成同一种语气。
- 有没有留下“当然可以、以下是、希望能帮到你”等聊天残留。
- 有没有过度使用机械对照句式。
```

- [x] **Step 4: Run metadata tests**

Run:

```bash
uv run pytest tests/test_skill_metadata.py
```

Expected:

```text
5 passed
```

- [x] **Step 5: Commit skill entrypoint**

Run:

```bash
git add zh-human-writing/SKILL.md tests/test_skill_metadata.py
git commit -m "feat: tighten Chinese writing skill entrypoint"
```

---

## Task 5: Build `patterns-zh.md` v0.1

**Files:**
- Modify: `zh-human-writing/references/patterns-zh.md`

- [x] **Step 1: Replace the stub with a full structure**

Use this top-level structure:

```markdown
# 中文 AI 味模式库

本文件用于沉淀中文写作中常见的 AI 味模式。它提供审稿线索，不提供 AI 判定结论。单个词或单个句式不能证明文本由 AI 生成，必须结合体裁、上下文、事实密度和作者意图判断。

## 使用方法

1. 先判断体裁。
2. 再看多种信号是否同时出现。
3. 优先改信息结构，其次改句子，最后才处理词。
4. 每条规则都要看误伤风险。

## 分类索引

- P01-P06：空泛时代背景
- P07-P12：宏大意义拔高
- P13-P18：宣传稿和公文腔
- P19-P24：机械结构
- P25-P30：模糊归因
- P31-P36：假装客观的中性腔
- P37-P42：翻译腔
- P43-P48：Markdown / chatbot 残留
```

- [x] **Step 2: Add entries P01-P06 for empty background**

Each entry must use this exact heading pattern: `### P01 空泛时代背景：随着……快速发展`.

Required entries:

- P01 空泛时代背景：随着……快速发展
- P02 空泛时代背景：在……背景下
- P03 空泛时代背景：近年来受到广泛关注
- P04 空泛时代背景：时代浪潮和趋势套壳
- P05 空泛时代背景：先讲行业再讲对象
- P06 空泛时代背景：没有时间锚点的历史转折

Entry template:

```markdown
### P01 空泛时代背景：随着……快速发展

**触发信号**

- 随着……的快速发展
- 随着……的不断推进
- 随着……的日益成熟

**为什么像 AI**

这类句子通常没有提供时间、事件、数据或真实约束，只是在正文前加一层万能背景。

**误伤风险**

政策文件、课题申报和正式报告有时确实需要背景句。保留时必须给出具体时间、政策、事件或研究脉络。

**改写原则**

直接进入当前对象；需要背景时，用具体条件替代抽象趋势。

**Before**

随着大模型技术的快速发展，智能体系统在企业数字化转型中发挥着越来越重要的作用。

**After**

这个智能体系统先解决客服工单分流问题：每天约 300 条工单里，有一半只是查状态和补材料。

**适用体裁**

技术说明、项目汇报、产品文案、公众号 / 随笔。
```

- [x] **Step 3: Add entries P07-P12 for inflated significance**

Required entries:

- P07 宏大意义拔高：具有重要意义
- P08 宏大意义拔高：发挥重要作用
- P09 宏大意义拔高：提供新的机遇
- P10 宏大意义拔高：推动高质量发展
- P11 宏大意义拔高：迈上新台阶
- P12 宏大意义拔高：从局部功能跳到行业变革

Every entry must include a before/after where the after names impact object, scope, and limitation.

- [x] **Step 4: Add entries P13-P18 for promotional and officialese wording**

Required entries:

- P13 宣传稿和公文腔：赋能 / 助力
- P14 宣传稿和公文腔：打造 / 构建
- P15 宣传稿和公文腔：闭环 / 生态 / 底座
- P16 宣传稿和公文腔：抓手 / 路径 / 标杆
- P17 宣传稿和公文腔：协同推进
- P18 宣传稿和公文腔：全方位 / 多维度 / 立体化

Each entry must say when the term can be retained, because many of these words are normal in organizational documents.

- [x] **Step 5: Add entries P19-P24 for mechanical structure**

Required entries:

- P19 机械结构：首先其次最后
- P20 机械结构：一方面另一方面
- P21 机械结构：总而言之 / 综上所述
- P22 机械结构：三点式强行并列
- P23 机械结构：每段同长度同节奏
- P24 机械结构：标题比内容更完整

At least two entries must show how to replace fake order with real cause, priority, or tradeoff.

- [x] **Step 6: Add entries P25-P30 for vague attribution**

Required entries:

- P25 模糊归因：有研究表明
- P26 模糊归因：业内人士认为
- P27 模糊归因：相关专家指出
- P28 模糊归因：不少用户反馈
- P29 模糊归因：实践证明
- P30 模糊归因：数据表明但没有数据

Each after example must either cite a concrete source placeholder such as `某项目 3 月回访记录` or remove the claim. Do not invent real institutions.

- [x] **Step 7: Add entries P31-P36 for neutral summary voice**

Required entries:

- P31 假装客观的中性腔：没有主语
- P32 假装客观的中性腔：只罗列优缺点
- P33 假装客观的中性腔：没有取舍
- P34 假装客观的中性腔：不承认限制
- P35 假装客观的中性腔：把判断写成常识
- P36 假装客观的中性腔：所有段落都像摘要

Each entry must distinguish professional克制 from empty neutrality.

- [x] **Step 8: Add entries P37-P42 for translationese**

Required entries:

- P37 翻译腔：这不是关于……而是关于……
- P38 翻译腔：让我们深入探讨
- P39 翻译腔：关键组成部分
- P40 翻译腔：这标志着重要一步
- P41 翻译腔：关于……的问题
- P42 翻译腔：过密名词化

Keep this section aligned with the repo writing rule: do not overuse contrastive “不是……而是……” phrasing in explanations or examples.

- [x] **Step 9: Add entries P43-P48 for Markdown and chatbot residue**

Required entries:

- P43 Chatbot 残留：当然可以
- P44 Chatbot 残留：以下是
- P45 Chatbot 残留：希望能帮到你
- P46 Chatbot 残留：如果你需要我还可以
- P47 Markdown 残留：粗体标题堆叠
- P48 Emoji 和符号化口吻滥用

Each entry must say when markdown or emoji can stay, such as social copy requested by the user.

- [x] **Step 10: Run content checker**

Run:

```bash
uv run python zh-human-writing/scripts/content_contract.py
```

Expected after this task only:

```text
PASS patterns: 48/48 entries in references/patterns-zh.md
FAIL genres: 0/7 entries in references/genre-guides-zh.md
FAIL examples: 0/14 entries in references/examples-zh.md
FAIL eval_cases: 0/28 entries in tests/eval_cases.md
```

- [x] **Step 11: Commit patterns**

Run:

```bash
git add zh-human-writing/references/patterns-zh.md
git commit -m "docs: add Chinese AI flavor pattern library"
```

---

## Task 6: Build `genre-guides-zh.md` v0.1

**Files:**
- Modify: `zh-human-writing/references/genre-guides-zh.md`

- [x] **Step 1: Replace the stub with usage rules**

Use this heading structure:

```markdown
# 中文体裁指南

同一段文字在不同体裁里会有不同的“人味”。先定体裁，再改语气、结构和信息密度。

## 通用判断顺序

1. 谁会读。
2. 读完要做什么。
3. 哪些事实不能变。
4. 哪些语气会越界。
5. 是否需要解释改动。
```

- [x] **Step 2: Add seven genre entries**

Use headings:

- `### G01 技术说明`
- `### G02 项目汇报`
- `### G03 现场口播`
- `### G04 公众号 / 随笔`
- `### G05 邮件 / 通知`
- `### G06 学术段落`
- `### G07 产品文案`

Each entry must contain:

```markdown
**应该像什么**

**常见 AI 味**

**允许第一人称吗**

**信息密度**

**改写动作**

**Before**

**After**

**不要越过的边界**
```

- [x] **Step 3: Add concrete genre constraints**

Include these constraints in the relevant entries:

- 技术说明：可以直接给命令、限制和失败条件；避免宣传化。
- 项目汇报：必须写进展、问题、取舍、风险和下一步；不要只写成果。
- 现场口播：短句可多一些，允许停顿；不要像书面总结。
- 公众号 / 随笔：允许主观判断；不能假装有个人经历。
- 邮件 / 通知：先讲动作和截止时间；少用套话。
- 学术段落：保留概念和来源边界；不要口语化到失去严谨。
- 产品文案：写对象、场景、限制和证据；少写愿景口号。

- [x] **Step 4: Run content checker**

Run:

```bash
uv run python zh-human-writing/scripts/content_contract.py
```

Expected:

```text
PASS patterns: 48/48 entries in references/patterns-zh.md
PASS genres: 7/7 entries in references/genre-guides-zh.md
FAIL examples: 0/14 entries in references/examples-zh.md
FAIL eval_cases: 0/28 entries in tests/eval_cases.md
```

- [x] **Step 5: Commit genre guide**

Run:

```bash
git add zh-human-writing/references/genre-guides-zh.md
git commit -m "docs: add Chinese genre writing guide"
```

---

## Task 7: Build Voice Calibration Guide

**Files:**
- Modify: `zh-human-writing/references/voice-calibration-zh.md`

- [x] **Step 1: Expand the guide around observable traits**

Use these sections:

```markdown
# 中文文风校准

文风校准只适用于用户本人提供或明确授权的样本。目标是保留表达习惯，不能模仿未授权第三方身份，不能补写样本里不存在的经历、数据或观点。

## 样本要求

## 观察维度

## 可迁移内容

## 不可迁移内容

## 校准输出格式

## 改写前检查

## 示例
```

- [x] **Step 2: Define sample requirements**

Include:

- 至少 2 段，最好 500-1500 字。
- 样本应与目标体裁相近。
- 样本不足时只做轻量校准，不做强模仿。
- 样本来源不清时，先询问是否为用户本人或已授权材料。

- [x] **Step 3: Define calibration output format**

Add this format:

```markdown
## 文风观察

- 句长：
- 段落：
- 主语：
- 标点：
- 词汇：
- 情绪强度：
- 具体度：

## 本次可迁移

- [可迁移点 1]
- [可迁移点 2]

## 本次不迁移

- [不迁移点 1]
- [不迁移点 2]
```

Use bracketed labels only as format labels in the reference. Do not leave unfinished content in the implemented examples.

- [x] **Step 4: Add one complete calibration example**

The example must include:

- A short user-owned sample.
- A bad AI-flavored draft.
- A calibrated rewrite.
- A note explaining which traits moved over.

- [x] **Step 5: Run tests**

Run:

```bash
uv run pytest tests/test_skill_metadata.py
```

Expected:

```text
5 passed
```

- [x] **Step 6: Commit voice guide**

Run:

```bash
git add zh-human-writing/references/voice-calibration-zh.md
git commit -m "docs: add Chinese voice calibration guide"
```

---

## Task 8: Build Examples And Evaluation Cases

**Files:**
- Modify: `zh-human-writing/references/examples-zh.md`
- Modify: `zh-human-writing/tests/eval_cases.md`

- [x] **Step 1: Add 14 complete examples**

Use headings:

- `### E01 技术说明：删掉万能背景`
- `### E02 技术说明：保留限制条件`
- `### E03 项目汇报：从成果堆叠改成进展和风险`
- `### E04 项目汇报：把宣传口吻改成具体动作`
- `### E05 现场口播：从书面总结改成可说出口`
- `### E06 现场口播：保留停顿和短句`
- `### E07 公众号 / 随笔：保留判断但去掉鸡汤`
- `### E08 公众号 / 随笔：不编造个人经历`
- `### E09 邮件 / 通知：先给动作`
- `### E10 邮件 / 通知：压掉公文腔`
- `### E11 学术段落：严谨但不模板化`
- `### E12 学术段落：处理模糊归因`
- `### E13 产品文案：从愿景口号到使用场景`
- `### E14 产品文案：保留卖点和限制`

Each example must contain:

```markdown
**任务**

**Before**

**After**

**改动说明**

- [具体改动]
- [具体改动]
```

- [x] **Step 2: Add 28 eval cases**

Use headings `### V01 ...` through `### V28 ...`.

Distribution:

- V01-V04 技术说明
- V05-V08 项目汇报
- V09-V12 现场口播
- V13-V16 公众号 / 随笔
- V17-V20 邮件 / 通知
- V21-V24 学术段落
- V25-V28 产品文案

Each case must contain:

```markdown
**输入文本**

**目标体裁**

**主要问题**

**期望改写方向**

**不允许改动的信息**

**拒收条件**
```

- [x] **Step 3: Include explicit negative tests in eval cases**

Add at least:

- 5 cases where the rewrite must not become too casual.
- 5 cases where the rewrite must not invent details.
- 4 cases where official terms may be retained if made concrete.
- 4 cases where first person is inappropriate.
- 4 cases where first person is acceptable.

- [x] **Step 4: Run content checker**

Run:

```bash
uv run python zh-human-writing/scripts/content_contract.py
```

Expected:

```text
PASS patterns: 48/48 entries in references/patterns-zh.md
PASS genres: 7/7 entries in references/genre-guides-zh.md
PASS examples: 14/14 entries in references/examples-zh.md
PASS eval_cases: 28/28 entries in tests/eval_cases.md
```

- [x] **Step 5: Run all tests**

Run:

```bash
uv run pytest
```

Expected:

```text
all tests pass
```

- [x] **Step 6: Commit examples and eval cases**

Run:

```bash
git add zh-human-writing/references/examples-zh.md zh-human-writing/tests/eval_cases.md
git commit -m "docs: add Chinese writing examples and eval cases"
```

---

## Task 9: Add Local Install Script And README Workflow

**Files:**
- Create: `scripts/install-local.sh`
- Modify: `README.md`
- Maybe modify: `docs/feasibility-and-execution-plan.md` if implemented behavior differs from the research plan

- [x] **Step 1: Create local install script**

Create `scripts/install-local.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

skill_name="zh-human-writing"
repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source_dir="$repo_root/$skill_name"
codex_home="${CODEX_HOME:-$HOME/.codex}"
target_dir="$codex_home/skills/$skill_name"

mkdir -p "$target_dir"
rsync -a --delete "$source_dir/" "$target_dir/"

echo "Installed $skill_name to \$CODEX_HOME/skills/$skill_name"
echo "Restart Codex before expecting the skill to be rediscovered."
```

- [x] **Step 2: Make script executable**

Run:

```bash
chmod +x scripts/install-local.sh
```

Expected: command exits with status 0.

- [x] **Step 3: Rewrite README as the main developer entry**

README must include:

- What the skill is for.
- What it refuses to do.
- Project structure.
- Development commands:

```bash
uv run pytest
uv run python zh-human-writing/scripts/content_contract.py
printf '随着技术的快速发展，这一方案具有重要意义。' | uv run python zh-human-writing/scripts/audit_text.py
```

- Local install command:

```bash
scripts/install-local.sh
```

- Restart note:

```text
安装后重启 Codex，让技能目录重新被发现。
```

- Manual smoke prompt:

```text
使用 zh-human-writing 改写这段项目汇报，去掉空泛背景和宣传腔，但不要编造数据：
随着大模型技术的快速发展，智能体系统在企业数字化转型中发挥着越来越重要的作用。我们通过构建全流程闭环，助力业务效率迈上新台阶。
```

- [x] **Step 4: Run tests and README command smoke**

Run:

```bash
uv run pytest
uv run python zh-human-writing/scripts/content_contract.py
printf '随着技术的快速发展，这一方案具有重要意义。' | uv run python zh-human-writing/scripts/audit_text.py
```

Expected:

```text
pytest passes
content contract passes
audit output includes BG001 and MAG001
```

- [x] **Step 5: Commit install/docs**

Run:

```bash
git add README.md scripts/install-local.sh docs/feasibility-and-execution-plan.md
git commit -m "docs: add local install and verification workflow"
```

If `docs/feasibility-and-execution-plan.md` did not change, omit it from `git add`.

---

## Task 10: Perform Real Skill Smoke Validation

**Files:**
- Modify: `docs/superpowers/plans/2026-04-24-zh-human-writing-v0-1.md`
- Maybe modify: `README.md`
- Maybe modify: `zh-human-writing/references/*.md`

- [x] **Step 1: Install locally**

Run:

```bash
scripts/install-local.sh
```

Expected:

```text
Installed zh-human-writing to $CODEX_HOME/skills/zh-human-writing
Restart Codex before expecting the skill to be rediscovered.
```

- [x] **Step 2: Verify installed files without hardcoded paths**

Run:

```bash
test -f "${CODEX_HOME:-$HOME/.codex}/skills/zh-human-writing/SKILL.md"
test -f "${CODEX_HOME:-$HOME/.codex}/skills/zh-human-writing/references/patterns-zh.md"
test -f "${CODEX_HOME:-$HOME/.codex}/skills/zh-human-writing/scripts/audit_text.py"
```

Expected: all commands exit with status 0.

- [x] **Step 3: Run local audit script through installed copy**

Run:

```bash
printf '当然可以！以下是优化后的内容。' | python "${CODEX_HOME:-$HOME/.codex}/skills/zh-human-writing/scripts/audit_text.py"
```

Expected includes:

```text
BOT001
```

- [x] **Step 4: Restart Codex before agent-level validation**

Close and reopen Codex so the installed skill can be discovered. This is an operational step; do not claim agent-level discovery worked until after restart.

- [x] **Step 5: Run three manual prompts after restart**

Prompt 1:

```text
使用 zh-human-writing 改写这段项目汇报，去掉空泛背景和宣传腔，但不要编造数据：
随着大模型技术的快速发展，智能体系统在企业数字化转型中发挥着越来越重要的作用。我们通过构建全流程闭环，助力业务效率迈上新台阶。
```

Accept if:

- Removes the generic background.
- Replaces “闭环 / 助力 / 新台阶” with concrete actions or asks for missing facts.
- Does not invent metrics.

Prompt 2:

```text
用 zh-human-writing 审稿，不要重写。指出这段哪里像 AI 写的：
近年来，心理健康服务受到广泛关注。该系统通过多维度协同机制，为用户提供更加高效、便捷、智能的服务体验，具有重要现实意义。
```

Accept if:

- Lists specific issues.
- Mentions false-positive or missing-context limits.
- Does not claim the text must be AI-generated.

Prompt 3:

```text
用 zh-human-writing 把这段改成现场口播稿：
本研究基于多源数据融合方法构建用户画像模型，并进一步探讨其在个性化干预场景中的应用价值。
```

Accept if:

- Uses shorter spoken sentences.
- Keeps the academic meaning.
- Does not add fabricated study results.

- [x] **Step 6: Record validation notes in this plan**

Add a short section near the end:

```markdown
## Validation Notes

- [date] Local install script: pass/fail, command summary.
- [date] Installed-copy script smoke: pass/fail, command summary.
- [date] Agent-level prompt 1: pass/fail, issue summary.
- [date] Agent-level prompt 2: pass/fail, issue summary.
- [date] Agent-level prompt 3: pass/fail, issue summary.
```

Use concrete dates when filling the notes.

- [x] **Step 7: Patch issues found during smoke validation**

If prompts reveal weak behavior, patch the most relevant file:

- Trigger/discovery issue: `zh-human-writing/SKILL.md`
- Pattern miss: `zh-human-writing/references/patterns-zh.md`
- Genre mismatch: `zh-human-writing/references/genre-guides-zh.md`
- Unsafe style mimicry: `zh-human-writing/references/voice-calibration-zh.md`
- Example gap: `zh-human-writing/references/examples-zh.md`

After patching, rerun:

```bash
uv run pytest
uv run python zh-human-writing/scripts/content_contract.py
scripts/install-local.sh
```

- [x] **Step 8: Commit validation adjustments**

Run:

```bash
git add zh-human-writing README.md docs/superpowers/plans/2026-04-24-zh-human-writing-v0-1.md
git commit -m "test: validate zh-human-writing skill locally"
```

If `README.md` did not change, omit it from `git add`.

---

## Task 11: Final Integration Review And Closeout

**Files:**
- Modify: `README.md`
- Modify: `docs/feasibility-and-execution-plan.md` if the implementation diverged
- Modify: `docs/superpowers/plans/2026-04-24-zh-human-writing-v0-1.md`

- [x] **Step 1: Run full verification**

Run:

```bash
uv run pytest
uv run python zh-human-writing/scripts/content_contract.py
printf '随着技术的快速发展，这一方案具有重要意义。' | uv run python zh-human-writing/scripts/audit_text.py
git diff --check
git status --short
```

Expected:

```text
pytest passes
content contract passes
audit output includes BG001 and MAG001
git diff --check has no output
git status shows only intentional files before final commit
```

- [x] **Step 2: Review AGENTS and README sync**

Checklist:

- README includes current commands and install flow.
- README explains the safety boundary.
- README does not mention scripts or files that do not exist.
- The feasibility document remains accurate or is updated.
- No file contains local machine-specific paths.
- This plan has all completed tasks checked off or has explicit blocking notes.

- [x] **Step 3: Search for unfinished markers and local paths**

Run:

```bash
rg -n "TO""DO|TB""D|/""Users/|/""var/folders/|/""tmp/" README.md docs zh-human-writing tests scripts pyproject.toml
```

Expected:

```text
no matches
```

If matches appear in legitimate explanatory text, rewrite them to concrete wording or generic environment variables.

- [x] **Step 4: Decide plan file lifecycle**

Only after all tasks pass:

- If the user wants to keep execution history, retain this plan and leave every checkbox checked.
- If the user wants a clean repo after completion, move final validation notes into `README.md` or a concise docs file, then delete this plan.

Do not delete this plan while any checkbox remains open, any validation is missing, or any blocking note is unresolved.

- [x] **Step 5: Final commit**

Run:

```bash
git add README.md docs zh-human-writing tests scripts pyproject.toml .gitignore
git commit -m "feat: complete zh-human-writing v0.1 skill"
```

Expected: one final integration commit if there were any remaining staged changes.

---

## Implementation Order Summary

1. Add `uv`/pytest harness and metadata tests.
2. Add content contract checker.
3. Add audit script with tests.
4. Tighten `SKILL.md`.
5. Write 48 pattern entries.
6. Write 7 genre guides.
7. Write voice calibration guide.
8. Write 14 examples and 28 eval cases.
9. Add install script and README workflow.
10. Install locally and validate in a fresh `codex exec --ephemeral` process.
11. Run final integration review, sync docs, and close out the plan.

## Completion Criteria

The work is complete only when:

- `uv run pytest` passes.
- `uv run python zh-human-writing/scripts/content_contract.py` passes.
- `zh-human-writing/scripts/audit_text.py` works from stdin and file input.
- Local install copies `SKILL.md`, references, scripts, and tests to the active Codex skills directory.
- Fresh `codex exec --ephemeral` prompts show the installed skill behavior is usable.
- README and feasibility docs match the implemented behavior.
- No local absolute paths or unfinished markers remain.
- This plan is either fully checked and retained, or deleted after its final notes are moved into durable docs.

## Validation Notes

- 2026-04-24: `uv run pytest` passed with 17 tests.
- 2026-04-24: `uv run python zh-human-writing/scripts/content_contract.py` passed for 48 patterns, 7 genres, 14 examples, and 28 eval cases.
- 2026-04-24: `printf '随着技术的快速发展，这一方案具有重要意义。' | uv run python zh-human-writing/scripts/audit_text.py` returned `BG001` and `MAG001`.
- 2026-04-24: `scripts/install-local.sh` installed the skill into `$CODEX_HOME/skills/zh-human-writing`; installed-copy file checks passed for `SKILL.md`, `references/patterns-zh.md`, and `scripts/audit_text.py`.
- 2026-04-24: Installed-copy smoke passed: `printf '当然可以！以下是优化后的内容。' | python "${CODEX_HOME:-$HOME/.codex}/skills/zh-human-writing/scripts/audit_text.py"` returned `BOT001` for both chat residues.
- 2026-04-24: Agent-level prompt 1 passed via fresh `codex exec --ephemeral`; the response removed generic background and promotional wording without inventing metrics.
- 2026-04-24: Agent-level prompt 2 passed via fresh `codex exec --ephemeral`; the response used review format and did not rewrite the text.
- 2026-04-24: Agent-level prompt 3 passed via fresh `codex exec --ephemeral`; the response converted the academic sentence into spoken Chinese while preserving the research meaning.
- 2026-04-24: Spec review failed once on eval distribution, contract strictness, title alignment, voice sample requirement, and plan notes; all implementation issues were fixed, and re-review found only the missing plan validation notes.
- 2026-04-24: Code quality review failed once on incomplete title contracts, stale plan current-state notes, and missing file-path audit test; all three were fixed.
- 2026-04-24: Final plan notes were filled and all checkboxes were synchronized before closeout.
