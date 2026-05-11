from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "zh-human-writing"
SKILL_FILE = SKILL_DIR / "SKILL.md"
TRANSLATION_DIR = ROOT / "translation-craft"
TRANSLATION_FILE = TRANSLATION_DIR / "SKILL.md"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_skill_frontmatter_matches_directory_name():
    text = read_text(SKILL_FILE)
    assert text.startswith("---\n")
    frontmatter = text.split("---", 2)[1]
    assert "name: zh-human-writing" in frontmatter
    assert "中文人味写作" in text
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
        "references/copy-edit-checklist-zh.md",
        "references/natural-writing-quality-rubric-zh.md",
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
        ignored_parts = {".git", ".venv", ".pytest_cache", ".ruff_cache"}
        if ignored_parts.intersection(path.parts) or path.is_dir() or path.suffix not in checked_suffixes:
            continue
        text = read_text(path)
        for fragment in forbidden_fragments:
            assert fragment not in text, f"{path} contains {fragment}"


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


def test_zh_human_writing_routes_translation_to_translation_craft():
    text = read_text(SKILL_FILE)
    assert "translation-craft" in text
    assert "中英互译" in text
    assert "references/copy-edit-checklist-zh.md" in text
    assert "references/natural-writing-quality-rubric-zh.md" in text


def test_translation_craft_skill_has_domain_reference_and_boundaries():
    text = read_text(TRANSLATION_FILE)
    reference = TRANSLATION_DIR / "references" / "domain-checklists.md"
    assert text.startswith("---\n")
    assert "name: translation-craft" in text
    assert "description:" in text
    assert "references/domain-checklists.md" in text
    assert "专业人士复核" in text
    assert reference.exists()
    reference_text = read_text(reference)
    for phrase in ["学术", "商务", "技术", "法律"]:
        assert phrase in reference_text
