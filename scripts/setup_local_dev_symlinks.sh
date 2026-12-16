#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
GEMINI_CONFIG_DIR="${HOME}/.gemini/config"
GEMINI_SKILLS_DIR="${GEMINI_CONFIG_DIR}/skills"

echo "==> Configuring Antigravity local dev integration from ${REPO_DIR}"

mkdir -p "${GEMINI_CONFIG_DIR}"
mkdir -p "${GEMINI_SKILLS_DIR}"

link_skill() {
  local skill_name="$1"
  local target_src="${REPO_DIR}/skills/${skill_name}"
  local target_link="${GEMINI_SKILLS_DIR}/${skill_name}"

  if [ ! -L "${target_link}" ] && [ -e "${target_link}" ]; then
    echo "  [WARN] Path '${target_link}' already exists and is not a symlink. Skipping."
    return
  fi
  if [ ! -L "${target_link}" ]; then
    ln -s "${target_src}" "${target_link}"
  fi
  if [ -f "${target_link}/SKILL.md" ]; then
    echo "  [OK] Skill '${skill_name}' is linked: ${target_link}"
  else
    echo "  [WARN] Missing ${target_link}/SKILL.md. Check the link and the sibling agents_md checkout."
  fi
}

# Link skills
echo "==> Linking skills into ${GEMINI_SKILLS_DIR}"
link_skill "codememory"
link_skill "concise-mode"
link_skill "iterative-testing"
link_skill "opencode-bridge"

# Symlink mcp_config.json if empty or missing
MCP_TARGET="${GEMINI_CONFIG_DIR}/mcp_config.json"
if [ ! -s "${MCP_TARGET}" ]; then
  echo "==> Populating ${MCP_TARGET} from my_antigravity/mcp_config.json"
  cp "${REPO_DIR}/mcp_config.json" "${MCP_TARGET}"
  echo "  [CREATED] Copied baseline mcp_config.json"
else
  echo "  [OK] ${MCP_TARGET} already exists and has content."
fi

echo "==> Setup complete! Antigravity is integrated with my_antigravity, agents_md, and Codememory."
