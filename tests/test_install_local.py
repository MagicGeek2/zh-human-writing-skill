import os
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "install-local.sh"


def test_install_local_installs_both_skills_to_configurable_root(tmp_path):
    skill_root = tmp_path / "skills"
    stale_metadata = skill_root / "zh-human-writing" / ".DS_Store"
    stale_metadata.parent.mkdir(parents=True)
    stale_metadata.write_text("local metadata")
    env = {**os.environ, "SKILL_ROOT": str(skill_root)}

    completed = subprocess.run(
        [str(SCRIPT)],
        cwd=ROOT,
        env=env,
        text=True,
        capture_output=True,
        check=True,
    )

    assert (skill_root / "zh-human-writing" / "SKILL.md").exists()
    assert (skill_root / "translation-craft" / "SKILL.md").exists()
    assert not stale_metadata.exists()
    assert "Installed zh-human-writing" in completed.stdout
    assert "Installed translation-craft" in completed.stdout

def test_install_local_refuses_existing_symlink_target(tmp_path):
    skill_root = tmp_path / "skills"
    external_target = tmp_path / "external-target"
    target = skill_root / "zh-human-writing"
    external_target.mkdir(parents=True)
    target.parent.mkdir(parents=True)
    target.symlink_to(external_target, target_is_directory=True)
    env = {**os.environ, "SKILL_ROOT": str(skill_root)}

    completed = subprocess.run(
        [str(SCRIPT)],
        cwd=ROOT,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )

    assert completed.returncode != 0
    assert "target is a symlink" in completed.stderr
    assert not (external_target / "SKILL.md").exists()

def test_install_local_refuses_existing_non_directory_target(tmp_path):
    skill_root = tmp_path / "skills"
    target = skill_root / "translation-craft"
    target.parent.mkdir(parents=True)
    target.write_text("not a directory")
    env = {**os.environ, "SKILL_ROOT": str(skill_root)}

    completed = subprocess.run(
        [str(SCRIPT)],
        cwd=ROOT,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )

    assert completed.returncode != 0
    assert "target exists and is not a directory" in completed.stderr
    assert target.read_text() == "not a directory"

