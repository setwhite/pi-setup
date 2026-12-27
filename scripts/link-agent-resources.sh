#!/usr/bin/env bash
# 链接 AGENTS.md 和 skills。显式指定 --prompts 时也链接提示模板目录。
# 真源内容留在原地，本地只留链接，改动直接落进真源。
set -euo pipefail

if [ -z "${BASH_VERSION:-}" ]; then
  echo "请用 bash 运行: bash $0" >&2
  exit 1
fi

local_dir="${HOME}/.pi/agent"
source_dir=""
link_prompts=0
dry_run=0

usage() {
  cat <<'EOF'
用法: scripts/link-agent-resources.sh [-l DIR] [-s DIR] [--prompts] [-n]

把本地 agent 目录里的 AGENTS.md 与 skills 换成指向真源目录的符号链接。

选项:
  -l, --local DIR   本地 agent 目录，默认 ~/.pi/agent
  -s, --source DIR  真源目录，默认脚本所在仓库根
      --prompts     一并链接整个 prompts 目录，不合并已有模板
  -n, --dry-run     只打印将要执行的操作
  -h, --help        显示本帮助

真源约定:
  AGENTS.md 放在 <source>/AGENTS.md 或 <source>/config/AGENTS.md
  skills 目录放在 <source>/skills
  指定 --prompts 时，模板目录放在 <source>/prompts

被替换的实体文件与目录移到 <local 同级>/<local 名字>.backup-<时间戳>/。
EOF
}

die() {
  echo "错误: $*" >&2
  exit 1
}

while [ $# -gt 0 ]; do
  case "$1" in
    -l | --local)
      [ -n "${2:-}" ] || die "$1 需要一个目录参数"
      local_dir="$2"
      shift 2
      ;;
    -s | --source)
      [ -n "${2:-}" ] || die "$1 需要一个目录参数"
      source_dir="$2"
      shift 2
      ;;
    --prompts)
      link_prompts=1
      shift
      ;;
    -n | --dry-run)
      dry_run=1
      shift
      ;;
    -h | --help)
      usage
      exit 0
      ;;
    *)
      echo "未知参数: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ -z "$source_dir" ]; then
  source_dir="$(cd "$script_dir/.." && pwd)"
fi

if [ "$dry_run" = 0 ]; then
  mkdir -p "$local_dir"
fi
if [ -d "$local_dir" ]; then
  local_dir="$(cd "$local_dir" && pwd)"
else
  case "$local_dir" in
    /* | [A-Za-z]:*) ;;
    *) local_dir="$PWD/$local_dir" ;;
  esac
fi
source_dir="$(cd "$source_dir" && pwd)"
[ "$local_dir" != "$source_dir" ] || die "本地目录与真源目录相同，无需链接"

agents_target=""
for candidate in "$source_dir/AGENTS.md" "$source_dir/config/AGENTS.md"; do
  if [ -f "$candidate" ]; then
    agents_target="$candidate"
    break
  fi
done
[ -n "$agents_target" ] || die "在 $source_dir 下找不到 AGENTS.md 或 config/AGENTS.md"

skills_target="$source_dir/skills"
[ -d "$skills_target" ] || die "在 $source_dir 下找不到 skills 目录"
if [ "$link_prompts" = 1 ] && [ ! -d "$source_dir/prompts" ]; then
  die "在 $source_dir 下找不到 prompts 目录"
fi

backup_dir=""

backup() {
  local path="$1"
  if [ -z "$backup_dir" ]; then
    backup_dir="$(dirname "$local_dir")/$(basename "$local_dir").backup-$(date +%Y%m%d-%H%M%S)"
    echo "备份目录: $backup_dir"
    mkdir -p "$backup_dir"
  fi
  if ! mv "$path" "$backup_dir/"; then
    die "移动失败: $path（路径被占用时先退出正在使用它的程序，例如 pi）"
  fi
  echo "已备份: $path"
}

# Windows 上 ln -s 默认复制文件，必须让 MSYS 建真符号链接。
# 该变量要以 winsymlinks 开头才生效。
create_link() {
  local target="$1" link="$2"
  if [ -n "${MSYSTEM:-}" ] || [ -n "${MSYS:-}" ] || command -v cygpath >/dev/null 2>&1; then
    MSYS="winsymlinks:nativestrict${MSYS:+,$MSYS}" ln -s "$target" "$link"
  else
    ln -s "$target" "$link"
  fi
}

link_resource() {
  local label="$1" link_path="$2" target="$3"
  local action="新建链接"

  if [ -L "$link_path" ]; then
    local current
    current="$(readlink "$link_path")"
    if [ "$current" = "$target" ]; then
      echo "$label 已链接到 $target，跳过"
      return
    fi
    action="替换指向 $current 的旧链接"
  elif [ -e "$link_path" ]; then
    action="备份实体文件后链接"
  fi

  if [ "$dry_run" = 1 ]; then
    echo "[dry-run] $label: $action -> $target"
    return
  fi

  if [ -L "$link_path" ]; then
    rm "$link_path"
  elif [ -e "$link_path" ]; then
    backup "$link_path"
  fi

  if ! create_link "$target" "$link_path"; then
    echo "错误: 创建链接失败: $link_path" >&2
    echo "Windows 上先开开发者模式或以管理员运行，也可以改用目录联接（junction）。" >&2
    exit 1
  fi
  [ -L "$link_path" ] || die "创建链接后不是符号链接: $link_path"
  [ -e "$link_path" ] || die "链接无法解析: $link_path -> $target"
  echo "$label -> $target"
}

link_resource "AGENTS.md" "$local_dir/AGENTS.md" "$agents_target"
link_resource "skills" "$local_dir/skills" "$skills_target"
if [ "$link_prompts" = 1 ]; then
  link_resource "prompts" "$local_dir/prompts" "$source_dir/prompts"
fi

if [ "$dry_run" = 1 ]; then
  echo "dry-run 结束，未做任何改动。真源: $source_dir，本地: $local_dir"
else
  echo "完成: $local_dir 已链接到 $source_dir"
fi
