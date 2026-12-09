#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 git404x (https://github.com/git404x)

set -euo pipefail

SKILL_NAME="study-forge"
REPO="git404x/study-forge"
REF="${STUDY_FORGE_REF:-main}"
ITEMS=("SKILL.md" "references" "scripts" "LICENSE" "NOTICE")

MODE="global"
AGENTS=""
UNINSTALL=0
DRY_RUN=0
MAKE_ZIP=""

usage() {
  cat <<'EOF'
Study Forge installer (zero-dependency)

Usage:
  ./install.sh [options]
  curl -fsSL https://raw.githubusercontent.com/git404x/study-forge/main/install.sh | bash -s -- [options]

Options:
  --project              Install into ./.agents/skills/study-forge in current workspace
  --agent <list>         Comma-separated: agy,antigravity,gemini,claude,agents,all
  --zip [path]           Build study-forge.zip (wrapped in study-forge/) for Claude.ai upload
  --uninstall            Remove installed study-forge skill directories
  --dry-run              Print planned actions without writing files
  -h, --help             Show this help
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --project) MODE="project"; shift ;;
    --agent)
      [ $# -ge 2 ] || { echo "Error: --agent requires a value" >&2; exit 1; }
      AGENTS="$2"; shift 2 ;;
    --zip)
      if [ $# -ge 2 ] && [[ "$2" != -* ]]; then
        MAKE_ZIP="$2"; shift 2
      else
        MAKE_ZIP="${SKILL_NAME}.zip"; shift
      fi ;;
    --uninstall) UNINSTALL=1; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
  esac
done

TMP_DIR=""
cleanup() {
  if [ -n "$TMP_DIR" ] && [ -d "$TMP_DIR" ]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

resolve_source() {
  local script_dir=""
  if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
    script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  fi
  if [ -n "$script_dir" ] && [ -f "$script_dir/SKILL.md" ]; then
    printf '%s\n' "$script_dir"
    return
  fi
  TMP_DIR="$(mktemp -d)"
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL "https://github.com/${REPO}/archive/refs/heads/${REF}.tar.gz" | tar -xz -C "$TMP_DIR"
  elif command -v git >/dev/null 2>&1; then
    git clone --depth 1 --branch "$REF" "https://github.com/${REPO}.git" "$TMP_DIR/repo" >/dev/null 2>&1
  else
    echo "Error: curl or git is required for remote install." >&2
    exit 1
  fi
  find "$TMP_DIR" -maxdepth 2 -name "SKILL.md" -exec dirname {} \; | head -n 1
}

agent_target() {
  case "$1" in
    agy)         printf '%s\n' "$HOME/.gemini/config/skills" ;;
    antigravity) printf '%s\n' "$HOME/.gemini/antigravity/skills" ;;
    gemini)      printf '%s\n' "$HOME/.gemini/skills" ;;
    claude)      printf '%s\n' "$HOME/.claude/skills" ;;
    agents)      printf '%s\n' "$HOME/.agents/skills" ;;
    *) echo "Unknown agent: $1 (expected: agy, antigravity, gemini, claude, agents, all)" >&2; exit 1 ;;
  esac
}

detect_targets() {
  local found=()
  if [ -d "$HOME/.gemini/config" ]; then found+=("$HOME/.gemini/config/skills"); fi
  if [ -d "$HOME/.gemini/antigravity" ]; then found+=("$HOME/.gemini/antigravity/skills"); fi
  if [ -d "$HOME/.gemini/skills" ] || [ -f "$HOME/.gemini/settings.json" ] || command -v gemini >/dev/null 2>&1; then
    found+=("$HOME/.gemini/skills")
  fi
  if [ -d "$HOME/.claude" ]; then found+=("$HOME/.claude/skills"); fi
  if [ -d "$HOME/.agents" ]; then found+=("$HOME/.agents/skills"); fi
  if [ ${#found[@]} -eq 0 ]; then
    found+=("$HOME/.agents/skills")
  fi
  printf '%s\n' "${found[@]}"
}

collect_targets() {
  if [ "$MODE" = "project" ]; then
    printf '%s\n' "$(pwd)/.agents/skills"
    return
  fi
  if [ -n "$AGENTS" ]; then
    if [ "$AGENTS" = "all" ]; then
      for a in agy antigravity gemini claude agents; do agent_target "$a"; done
      return
    fi
    IFS=',' read -r -a list <<< "$AGENTS"
    for a in "${list[@]}"; do agent_target "$a"; done
    return
  fi
  detect_targets
}

build_zip() {
  local src="$1" out="$2"
  local stage
  stage="$(mktemp -d)"
  mkdir -p "$stage/$SKILL_NAME"
  for item in "${ITEMS[@]}"; do
    [ -e "$src/$item" ] && cp -R "$src/$item" "$stage/$SKILL_NAME/"
  done
  local abs_out
  abs_out="$(cd "$(dirname "$out")" && pwd)/$(basename "$out")"
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[dry-run] Would create $abs_out"
    rm -rf "$stage"
    return
  fi
  rm -f "$abs_out"
  if command -v python3 >/dev/null 2>&1; then
    python3 - "$stage" "$abs_out" "$SKILL_NAME" <<'PY'
import os, sys, zipfile
stage, out, name = sys.argv[1:4]
root = os.path.join(stage, name)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
    for dirpath, _, filenames in os.walk(root):
        for fn in sorted(filenames):
            full = os.path.join(dirpath, fn)
            zf.write(full, os.path.relpath(full, stage))
PY
  elif command -v zip >/dev/null 2>&1; then
    (cd "$stage" && zip -rq "$abs_out" "$SKILL_NAME")
  else
    rm -rf "$stage"
    echo "Error: python3 or zip is required for --zip." >&2
    exit 1
  fi
  rm -rf "$stage"
  echo "Created $abs_out (ready for Claude.ai upload)."
}

SRC_DIR=""
if [ -n "$MAKE_ZIP" ]; then
  SRC_DIR="$(resolve_source)"
  build_zip "$SRC_DIR" "$MAKE_ZIP"
  exit 0
fi

mapfile -t TARGET_BASES < <(collect_targets | awk '!seen[$0]++')

if [ "$UNINSTALL" -eq 1 ]; then
  for base in "${TARGET_BASES[@]}"; do
    dest="$base/$SKILL_NAME"
    if [ -e "$dest" ]; then
      if [ "$DRY_RUN" -eq 1 ]; then
        echo "[dry-run] Would remove $dest"
      else
        rm -rf "$dest"
        echo "Removed $dest"
      fi
    fi
  done
  exit 0
fi

SRC_DIR="$(resolve_source)"
for base in "${TARGET_BASES[@]}"; do
  dest="$base/$SKILL_NAME"
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[dry-run] Would install $SKILL_NAME -> $dest"
    continue
  fi
  mkdir -p "$dest"
  for item in "${ITEMS[@]}"; do
    if [ -e "$SRC_DIR/$item" ]; then
      rm -rf "${dest:?}/$item"
      cp -R "$SRC_DIR/$item" "$dest/"
    fi
  done
  echo "Installed $SKILL_NAME -> $dest"
done
exit 0
