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
EXPECTED_PATTERNS = module.EXPECTED_PATTERNS
EXPECTED_GENRES = module.EXPECTED_GENRES
EXPECTED_EXAMPLES = module.EXPECTED_EXAMPLES
EXPECTED_EVAL_GENRES = module.EXPECTED_EVAL_GENRES
REQUIRED_FIELDS = module.REQUIRED_FIELDS


def write_entries(path: Path, prefix: str, titles: list[str], genres: list[str] | None = None) -> None:
    lines = ["# Generated fixture"]
    for index, title in enumerate(titles, start=1):
        lines.append(f"### {title}")
        if prefix == "V" and genres:
            for field in REQUIRED_FIELDS[prefix]:
                value = genres[index - 1] if field == "目标体裁" else "fixture"
                lines.append(f"**{field}**：{value}")
        else:
            for field in REQUIRED_FIELDS[prefix]:
                lines.append(f"**{field}**：fixture")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def write_skill_fixture(skill_dir: Path, *, patterns: int, genres: int, examples: int, eval_cases: int) -> None:
    pattern_titles = EXPECTED_PATTERNS[:patterns]
    genre_titles = EXPECTED_GENRES[:genres]
    example_titles = EXPECTED_EXAMPLES[:examples]
    eval_titles = [f"V{index:02d} fixture" for index in range(1, eval_cases + 1)]
    write_entries(skill_dir / "references" / "patterns-zh.md", "P", pattern_titles)
    write_entries(skill_dir / "references" / "genre-guides-zh.md", "G", genre_titles)
    write_entries(skill_dir / "references" / "examples-zh.md", "E", example_titles)
    write_entries(
        skill_dir / "tests" / "eval_cases.md",
        "V",
        eval_titles,
        list(EXPECTED_EVAL_GENRES[:eval_cases]),
    )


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


def test_validate_all_rejects_wrong_eval_genre_distribution(tmp_path):
    skill_dir = tmp_path / "skill"
    write_skill_fixture(skill_dir, patterns=48, genres=7, examples=14, eval_cases=28)
    eval_path = skill_dir / "tests" / "eval_cases.md"
    text = eval_path.read_text(encoding="utf-8").replace("**目标体裁**：项目汇报", "**目标体裁**：正式通知", 1)
    eval_path.write_text(text, encoding="utf-8")

    report = validate_all(skill_dir)

    assert report["ok"] is False
    assert report["eval_cases"]["errors"]


def test_validate_all_rejects_missing_required_fields(tmp_path):
    skill_dir = tmp_path / "skill"
    write_skill_fixture(skill_dir, patterns=48, genres=7, examples=14, eval_cases=28)
    patterns_path = skill_dir / "references" / "patterns-zh.md"
    text = patterns_path.read_text(encoding="utf-8").replace("**误伤风险**：fixture\n", "", 1)
    patterns_path.write_text(text, encoding="utf-8")

    report = validate_all(skill_dir)

    assert report["ok"] is False
    assert "missing fields" in report["patterns"]["errors"][0]


def test_validate_all_rejects_wrong_pattern_title(tmp_path):
    skill_dir = tmp_path / "skill"
    write_skill_fixture(skill_dir, patterns=48, genres=7, examples=14, eval_cases=28)
    patterns_path = skill_dir / "references" / "patterns-zh.md"
    text = patterns_path.read_text(encoding="utf-8").replace("### P01 随着式开场", "### P01 错误标题", 1)
    patterns_path.write_text(text, encoding="utf-8")

    report = validate_all(skill_dir)

    assert report["ok"] is False
    assert "expected to contain" in report["patterns"]["errors"][0]


def test_validate_all_rejects_wrong_genre_title(tmp_path):
    skill_dir = tmp_path / "skill"
    write_skill_fixture(skill_dir, patterns=48, genres=7, examples=14, eval_cases=28)
    genres_path = skill_dir / "references" / "genre-guides-zh.md"
    text = genres_path.read_text(encoding="utf-8").replace("### G01 技术说明", "### G01 错误体裁", 1)
    genres_path.write_text(text, encoding="utf-8")

    report = validate_all(skill_dir)

    assert report["ok"] is False
    assert "expected to contain" in report["genres"]["errors"][0]
