from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCAL_SKILL_ENTRY = ROOT / ".codex" / "skills" / "中文人味写作"
SOURCE_SKILL_DIR = ROOT / "zh-human-writing"
TRANSLATION_ENTRY = ROOT / ".codex" / "skills" / "translation-craft"
TRANSLATION_SKILL_DIR = ROOT / "translation-craft"


def test_codex_app_local_skill_entry_points_to_source_tree():
    assert LOCAL_SKILL_ENTRY.exists()
    assert LOCAL_SKILL_ENTRY.resolve() == SOURCE_SKILL_DIR.resolve()
    assert (LOCAL_SKILL_ENTRY / "SKILL.md").resolve() == (SOURCE_SKILL_DIR / "SKILL.md").resolve()


def test_codex_app_local_skill_entry_is_not_a_copied_tree():
    assert LOCAL_SKILL_ENTRY.is_symlink()


def test_codex_app_translation_entry_points_to_source_tree():
    assert TRANSLATION_ENTRY.exists()
    assert TRANSLATION_ENTRY.resolve() == TRANSLATION_SKILL_DIR.resolve()
    assert (TRANSLATION_ENTRY / "SKILL.md").resolve() == (TRANSLATION_SKILL_DIR / "SKILL.md").resolve()


def test_codex_app_translation_entry_is_not_a_copied_tree():
    assert TRANSLATION_ENTRY.is_symlink()
