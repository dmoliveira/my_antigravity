#!/usr/bin/env python3
"""Antigravity Integration Doctor

Validates local environment, tool availability, symlinks, and configuration health.
"""

from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path
from threading import Thread

REPO_ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
GEMINI_CONFIG = HOME / ".gemini" / "config"
GEMINI_SKILLS = GEMINI_CONFIG / "skills"


def run_probe(env: dict[str, str], executable: str, *args: str, capture: bool = False) -> tuple[bool, str]:
    # Authentication output can include account and credential details.
    try:
        result = subprocess.run(
            [executable, *args],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            env=env,
            timeout=10,
            check=False,
            text=True,
            errors="replace",
        )
    except subprocess.TimeoutExpired:
        return False, "timed out after 10 seconds"
    except OSError:
        return False, "could not start"
    if result.returncode:
        return False, f"exit {result.returncode}"
    return True, (result.stdout or "").strip()


def check_cli(found: dict[str, str], env: dict[str, str]) -> int:
    # Run just the independent auth check off-thread. Always print in the same order.
    auth = (False, "probe failed")

    def check_auth() -> None:
        nonlocal auth
        auth = run_probe(env, found["gh"], "auth", "status")

    worker = Thread(target=check_auth) if "gh" in found else None
    if worker:
        worker.start()
    context = run_probe(env, found["oc"], "current", capture=True) if "oc" in found else None

    issues = 0
    if worker:
        worker.join()
        print("\n--- GitHub CLI Auth ---")
        ok, detail = auth
        if ok:
            print("[PASS] GitHub CLI is authenticated")
        else:
            print(f"[FAIL] GitHub CLI auth check failed ({detail}). Run `gh auth status`.")
            issues += 1
    if context:
        print("\n--- Codememory (oc) Context ---")
        ok, detail = context
        if ok:
            print("[PASS] Codememory active context:\n" + detail)
        else:
            print(f"[WARN] Codememory current failed ({detail})")
    return issues


def check_mcp(path: Path) -> int:
    label = "~/.gemini/config/mcp_config.json"
    try:
        info = path.stat()
        if not stat.S_ISREG(info.st_mode):
            raise ValueError
        if info.st_size:
            data = json.loads(path.read_text(encoding="utf-8"))
            servers = data.get("mcpServers", {}) if isinstance(data, dict) else None
            if not isinstance(servers, dict):
                raise ValueError
            print(f"[PASS] {label} valid ({len(servers)} servers: {', '.join(servers)})")
            return 0
    except FileNotFoundError:
        pass
    except (ValueError, RecursionError, OSError):
        print(f"[FAIL] Cannot read {label} as a JSON object with an optional mcpServers object")
        return 1
    print(f"[INFO] {label} is empty or not yet configured")
    return 0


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
    search_path = os.pathsep.join((str(HOME / ".local" / "bin"), os.environ.get("PATH", "")))
    env = {**os.environ, "PATH": search_path, "GH_PROMPT_DISABLED": "1", "GIT_TERMINAL_PROMPT": "0"}
    found = {}
    for tool, desc in tools.items():
        p = shutil.which(tool, path=search_path)
        if p:
            found[tool] = p
            print(f"[PASS] {tool:10} found at {p} ({desc})")
        else:
            print(f"[WARN] {tool:10} NOT found ({desc})")
            if tool in ("git", "gh", "oc"):
                issues += 1

    issues += check_cli(found, env)

    # 5. Check Antigravity Skills Links
    print("\n--- Antigravity Global Skills ---")
    expected_skills = ["codememory", "concise-mode", "iterative-testing", "opencode-bridge"]
    for s in expected_skills:
        skill_path = GEMINI_SKILLS / s
        if (skill_path / "SKILL.md").is_file():
            print(f"[PASS] Skill '{s}' is present in ~/.gemini/config/skills/")
        elif skill_path.is_symlink() or skill_path.exists():
            print(f"[FAIL] Skill '{s}' is missing SKILL.md; check {skill_path}")
            issues += 1
        else:
            print(f"[INFO] Skill '{s}' not yet linked in ~/.gemini/config/skills/ (run setup script)")

    # 6. Check MCP Config
    print("\n--- Antigravity MCP Config ---")
    issues += check_mcp(GEMINI_CONFIG / "mcp_config.json")

    print("\n" + "=" * 60)
    if issues == 0:
        print(" All critical checks passed! Antigravity integration healthy.")
        return 0
    else:
        print(f" Doctor found {issues} critical issue(s).")
        return 1


if __name__ == "__main__":
    sys.exit(main())
