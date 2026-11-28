#!/usr/bin/env bash
set -euo pipefail

# my_antigravity standalone installer & ecosystem linker
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GEMINI_CONFIG_DIR="${HOME}/.gemini/config"

LINK_SIBLINGS=false
LINK_REPO=""
RUN_DOCTOR=true
NON_INTERACTIVE=false

show_help() {
  cat <<EOF
Usage: ./install.sh [OPTIONS]

Options:
  --link-siblings      Scan and symlink all sibling repos in parent directory
  --link-repo <PATH>   Symlink canonical AGENTS.md and .agents into target repository
  --skip-doctor        Skip post-install diagnostic checks
  --non-interactive    Run non-interactively without prompting
  -h, --help           Show this help message
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --link-siblings)
      LINK_SIBLINGS=true
      shift
      ;;
    --link-repo)
      shift
      if [ "$#" -eq 0 ]; then
        echo "Error: --link-repo requires a target path" >&2
        exit 1
      fi
      LINK_REPO="$1"
      shift
      ;;
    --skip-doctor)
      RUN_DOCTOR=false
      shift
      ;;
    --non-interactive)
      NON_INTERACTIVE=true
      shift
      ;;
    -h|--help)
      show_help
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      show_help
      exit 1
      ;;
  esac
done

echo "🪐 [my_antigravity] Starting installation and configuration..."

# 1. Run local dev symlinks
"${REPO_DIR}/scripts/setup_local_dev_symlinks.sh"

# 2. Link global checkout link in ~/.gemini/config/my_antigravity
GLOBAL_LINK="${GEMINI_CONFIG_DIR}/my_antigravity"
if [ -L "${GLOBAL_LINK}" ]; then
  echo "  [OK] ~/.gemini/config/my_antigravity already points to $(readlink "${GLOBAL_LINK}")"
elif [ -e "${GLOBAL_LINK}" ]; then
  echo "  [WARN] ~/.gemini/config/my_antigravity exists and is not a symlink. Keeping existing."
else
  ln -s "${REPO_DIR}" "${GLOBAL_LINK}"
  echo "  [CREATED] Linked ~/.gemini/config/my_antigravity -> ${REPO_DIR}"
fi

# 3. Handle external repository linking if requested
if [ -n "${LINK_REPO}" ]; then
  echo "==> Linking target repository: ${LINK_REPO}"
  python3 "${REPO_DIR}/scripts/repo_linker.py" "${LINK_REPO}"
fi

if [ "${LINK_SIBLINGS}" = true ]; then
  echo "==> Linking sibling repositories..."
  python3 "${REPO_DIR}/scripts/repo_linker.py" --siblings
fi

# 4. Run Doctor check
if [ "${RUN_DOCTOR}" = true ]; then
  echo "==> Running integration diagnostics..."
  python3 "${REPO_DIR}/scripts/doctor.py"
fi

echo ""
echo "🎉 my_antigravity is fully installed and integrated with Antigravity!"
echo "   Config path: ${GEMINI_CONFIG_DIR}"
echo "   Skills:      ${GEMINI_CONFIG_DIR}/skills"
echo "   Repo hub:    ${REPO_DIR}"
