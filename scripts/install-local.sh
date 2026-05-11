#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
skill_root="${SKILL_ROOT:-${AGENTS_HOME:-$HOME/.agents}/skills}"
skill_names=("zh-human-writing" "translation-craft")

mkdir -p "$skill_root"

for skill_name in "${skill_names[@]}"; do
  source_dir="$repo_root/$skill_name"
  target_dir="$skill_root/$skill_name"

  if [[ ! -d "$source_dir" ]]; then
    echo "Missing source skill: $source_dir" >&2
    exit 1
  fi

  if [[ -L "$target_dir" ]]; then
    echo "Refusing to install $skill_name: target is a symlink: $target_dir" >&2
    exit 1
  fi

  if [[ -e "$target_dir" && ! -d "$target_dir" ]]; then
    echo "Refusing to install $skill_name: target exists and is not a directory: $target_dir" >&2
    exit 1
  fi

  mkdir -p "$target_dir"
  rsync -a --delete --delete-excluded --exclude '.DS_Store' "$source_dir/" "$target_dir/"
  echo "Installed $skill_name to $skill_root/$skill_name"
done

echo "Restart Codex before expecting installed skills to be rediscovered."
