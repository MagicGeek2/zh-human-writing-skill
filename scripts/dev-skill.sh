#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
print_prompt=false
user_task=""

usage() {
  cat <<'EOF'
开发态运行 zh-human-writing skill，不安装到本机 Codex 技能目录。

用法：
  scripts/dev-skill.sh --prompt "改写：..."
  printf '审稿：...' | scripts/dev-skill.sh
  scripts/dev-skill.sh --print-prompt --prompt "改写：..."

选项：
  --prompt TEXT     直接传入用户任务。
  --print-prompt   只打印组装后的开发态提示，不调用 Codex。
  -h, --help       显示帮助。

说明：
  这个脚本从当前仓库读取 SKILL.md 和 references 文件，用于调试源码版本。
  需要验证 Codex 技能发现机制时，再显式运行 scripts/install-local.sh。
EOF
}

while (($# > 0)); do
  case "$1" in
    --prompt)
      if (($# < 2)); then
        echo "缺少 --prompt 的参数" >&2
        exit 2
      fi
      user_task="$2"
      shift 2
      ;;
    --print-prompt)
      print_prompt=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "未知参数：$1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ -z "$user_task" && ! -t 0 ]]; then
  user_task="$(cat)"
fi

if [[ -z "$user_task" ]]; then
  echo "请通过 --prompt 或 stdin 提供要调试的用户任务。" >&2
  exit 2
fi

emit_file_block() {
  local tag="$1"
  local relative_path="$2"
  local path="$repo_root/$relative_path"

  if [[ ! -f "$path" ]]; then
    echo "缺少文件：$relative_path" >&2
    exit 1
  fi

  printf '<%s path="%s">\n' "$tag" "$relative_path"
  cat "$path"
  printf '</%s>\n\n' "$tag"
}

build_prompt() {
  cat <<'EOF'
你正在以开发态使用本仓库里的 zh-human-writing skill。
请只依据下面嵌入的仓库源码版本执行任务；不要读取或依赖已安装的全局 skill。
如果源码规则与用户任务冲突，以用户任务为准，但必须遵守安全边界和事实边界。

EOF

  emit_file_block "skill" "zh-human-writing/SKILL.md"
  emit_file_block "reference" "zh-human-writing/references/patterns-zh.md"
  emit_file_block "reference" "zh-human-writing/references/genre-guides-zh.md"
  emit_file_block "reference" "zh-human-writing/references/voice-calibration-zh.md"
  emit_file_block "reference" "zh-human-writing/references/examples-zh.md"

  cat <<EOF
<user_task>
$user_task
</user_task>
EOF
}

if [[ "$print_prompt" == true ]]; then
  build_prompt
else
  answer_file="$(mktemp)"
  log_file="$(mktemp)"
  trap 'rm -f "$answer_file" "$log_file"' EXIT
  if ! build_prompt | codex exec --ephemeral -C "$repo_root" --output-last-message "$answer_file" - >"$log_file" 2>&1; then
    cat "$log_file" >&2
    exit 1
  fi
  cat "$answer_file"
fi
