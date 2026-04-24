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
