#!/usr/bin/env python3
"""Antigravity Integration Doctor

Validates local environment, tool availability, symlinks, and configuration health.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
GEMINI_CONFIG = HOME / ".gemini" / "config"
GEMINI_SKILLS = GEMINI_CONFIG / "skills"


def check_symlink(path: Path, expected_target_sub: str) -> bool:
    if not path.is_symlink():
        return False
    target = os.readlink(path)
    return expected_target_sub in target


def run_cmd(args: list[str]) -> tuple[int, str]:
    try:
        env = os.environ.copy()
        local_bin = str(HOME / ".local" / "bin")
        if local_bin not in env.get("PATH", ""):
            env["PATH"] = f"{local_bin}:{env.get('PATH', '')}"
        res = subprocess.run(args, capture_output=True, text=True, check=False, env=env)
        return res.returncode, (res.stdout + res.stderr).strip()
    except (subprocess.SubprocessError, OSError) as e:
        return 1, str(e)


def main() -> int:
    print("=" * 60)
    print(" Antigravity Integration Doctor")
    print("=" * 60)
    issues = 0

    # 1. Check AGENTS.md symlink
    agents_md = REPO_ROOT / "AGENTS.md"
    if agents_md.exists() and agents_md.is_symlink():
        target = os.readlink(agents_md)
        print(f"[PASS] AGENTS.md is symlinked -> {target}")
    else:
        print("[FAIL] AGENTS.md is missing or not a symlink")
        issues += 1

    # 2. Check Tooling
    tools = {
        "git": "Version control",
        "gh": "GitHub CLI",
        "oc": "Codememory work graph CLI",
        "opencode": "OpenCode CLI",
        "uv": "Fast Python package manager",
        "ruff": "Python linter / formatter",
        "tmux": "Terminal multiplexer",
        "make": "Build tool",
    }
    print("\n--- CLI Tooling ---")
    local_bin = HOME / ".local" / "bin"
    for tool, desc in tools.items():
        p = shutil.which(tool, path=f"{local_bin}:{os.environ.get('PATH', '')}")
        if p:
            print(f"[PASS] {tool:10} found at {p} ({desc})")
        else:
            print(f"[WARN] {tool:10} NOT found ({desc})")
            if tool in ("git", "gh", "oc"):
                issues += 1

    # 3. Check GitHub Auth
    print("\n--- GitHub CLI Auth ---")
    rc, out = run_cmd(["gh", "auth", "status"])
    if rc == 0:
        print("[PASS] GitHub CLI is authenticated")
    else:
        print(f"[FAIL] GitHub CLI is not authenticated:\n{out}")
        issues += 1

    # 4. Check Codememory Scope & Context
    print("\n--- Codememory (oc) Context ---")
    rc, out = run_cmd(["oc", "current"])
    if rc == 0:
        print("[PASS] Codememory active context:\n" + out)
    else:
        print(f"[WARN] Codememory current returned non-zero ({rc}): {out}")

    # 5. Check Antigravity Skills Links
    print("\n--- Antigravity Global Skills ---")
    expected_skills = ["codememory", "concise-mode", "iterative-testing", "opencode-bridge"]
    for s in expected_skills:
        skill_path = GEMINI_SKILLS / s
        if skill_path.exists():
            print(f"[PASS] Skill '{s}' is present in ~/.gemini/config/skills/")
        else:
            print(f"[INFO] Skill '{s}' not yet linked in ~/.gemini/config/skills/ (run setup script)")

    # 6. Check MCP Config
    print("\n--- Antigravity MCP Config ---")
    mcp_file = GEMINI_CONFIG / "mcp_config.json"
    if mcp_file.exists() and mcp_file.stat().st_size > 0:
        try:
            with open(mcp_file) as f:
                data = json.load(f)
            servers = list(data.get("mcpServers", {}).keys())
            print(f"[PASS] ~/.gemini/config/mcp_config.json valid ({len(servers)} servers: {', '.join(servers)})")
        except (json.JSONDecodeError, OSError) as e:
            print(f"[FAIL] Failed to parse ~/.gemini/config/mcp_config.json: {e}")
            issues += 1
    else:
        print("[INFO] ~/.gemini/config/mcp_config.json is empty or not yet configured")

    print("\n" + "=" * 60)
    if issues == 0:
        print(" All critical checks passed! Antigravity integration healthy.")
        return 0
    else:
        print(f" Doctor found {issues} critical issue(s).")
        return 1


if __name__ == "__main__":
    sys.exit(main())
