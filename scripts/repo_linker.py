#!/usr/bin/env python3
"""External Repository Linker & Ecosystem Scanner for Antigravity & AGENTS.md

Connects external projects with canonical AGENTS.md, scans repo contracts,
and verifies ecosystem standards (Stripe donation links, Codememory, .agents).
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PARENT_PROJECTS = REPO_ROOT.parent
CANONICAL_AGENTS_MD = PARENT_PROJECTS / "agents_md" / "AGENTS.md"
FALLBACK_AGENTS_MD = REPO_ROOT / "AGENTS.md"
STRIPE_URL = "https://buy.stripe.com/8x200i8bSgVe3Vl3g8bfO00"


def get_canonical_agents_source(target_repo: Path) -> Path:
    if CANONICAL_AGENTS_MD.exists():
        try:
            rel = os.path.relpath(CANONICAL_AGENTS_MD, target_repo)
            return Path(rel)
        except ValueError:
            return CANONICAL_AGENTS_MD
    try:
        rel = os.path.relpath(FALLBACK_AGENTS_MD, target_repo)
        return Path(rel)
    except ValueError:
        return FALLBACK_AGENTS_MD


def inspect_repo(repo: Path) -> dict[str, str | bool]:
    agents_link = repo / "AGENTS.md"
    agents_status = "MISSING"
    if agents_link.is_symlink():
        target = os.readlink(agents_link)
        if "agents_md" in target or "my_antigravity" in target:
            agents_status = "LINKED"
        else:
            agents_status = "DIFF-LINK"
    elif agents_link.exists():
        agents_status = "LOCAL-FILE"

    has_dot_agents = (repo / ".agents").is_dir()
    has_codememory = (repo / ".codememory").is_dir()

    readme = repo / "README.md"
    has_stripe = False
    if readme.exists():
        try:
            content = readme.read_text(encoding="utf-8", errors="ignore")
            has_stripe = STRIPE_URL in content
        except OSError:
            pass

    return {
        "name": repo.name,
        "agents": agents_status,
        "dot_agents": has_dot_agents,
        "codememory": has_codememory,
        "stripe": has_stripe,
    }


def scan_ecosystem(targets: list[Path]) -> None:
    print("=" * 85)
    print(f" Antigravity Ecosystem Scanner ({len(targets)} repositories)")
    print("=" * 85)
    print(f"{'Repository':<35} | {'AGENTS.md':<12} | {'.agents':<8} | {'Memory':<8} | {'Stripe':<6}")
    print("-" * 85)

    counts = {"LINKED": 0, "LOCAL-FILE": 0, "MISSING": 0, "STRIPE": 0}

    for t in targets:
        info = inspect_repo(t)
        agents_col = str(info["agents"])
        dot_agents_col = "YES" if info["dot_agents"] else "no"
        memory_col = "YES" if info["codememory"] else "no"
        stripe_col = "YES" if info["stripe"] else "no"

        if agents_col in counts:
            counts[agents_col] += 1
        if info["stripe"]:
            counts["STRIPE"] += 1

        print(f"{info['name']:<35} | {agents_col:<12} | {dot_agents_col:<8} | {memory_col:<8} | {stripe_col:<6}")

    print("=" * 85)
    print(
        f"Summary: Linked AGENTS.md: {counts['LINKED']}, Local AGENTS.md: {counts['LOCAL-FILE']}, "
        f"Missing: {counts['MISSING']}, With Stripe Link: {counts['STRIPE']}"
    )
    print("=" * 85)


def link_repo(target: Path, dry_run: bool = False) -> tuple[str, str]:
    if not target.is_dir():
        return "ERROR", f"{target} is not a directory"
    if not (target / ".git").exists():
        return "SKIP", f"{target.name}: not a git repository"

    agents_link = target / "AGENTS.md"
    src = get_canonical_agents_source(target)

    status = "OK"
    msg = ""

    if agents_link.is_symlink():
        current_target = os.readlink(agents_link)
        if "agents_md" in current_target or "my_antigravity" in current_target:
            status = "UP-TO-DATE"
            msg = f"already links to {current_target}"
        else:
            status = "DIFF-LINK"
            msg = f"points to different target {current_target}"
    elif agents_link.exists():
        status = "REGULAR-FILE"
        msg = "contains regular file (not modified for safety)"
    else:
        if not dry_run:
            try:
                os.symlink(str(src), agents_link)
                status = "LINKED"
                msg = f"created symlink -> {src}"
            except OSError as err:
                status = "ERROR"
                msg = f"failed to create symlink: {err}"
        else:
            status = "WOULD-LINK"
            msg = f"would link -> {src}"

    # Also ensure .agents folder exists if requested
    dot_agents = target / ".agents"
    if not dot_agents.exists() and not dry_run:
        try:
            dot_agents.mkdir(exist_ok=True)
        except OSError:
            pass

    return status, f"{target.name}: {msg}"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Link external repositories with canonical AGENTS.md contract & scan ecosystem."
    )
    parser.add_argument("repos", nargs="*", type=Path, help="Paths to target repositories")
    parser.add_argument("--siblings", action="store_true", help="Scan and link all sibling repos in parent directory")
    parser.add_argument("--scan", action="store_true", help="Audit and display contract & tooling status across repos")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without modifying filesystem")
    args = parser.parse_args()

    targets: list[Path] = []
    if args.siblings or args.scan:
        for p in sorted(PARENT_PROJECTS.iterdir()):
            if p.is_dir() and (p / ".git").exists() and p != REPO_ROOT:
                targets.append(p)
    elif args.repos:
        targets.extend(args.repos)
    else:
        parser.print_help()
        return 1

    if args.scan:
        scan_ecosystem(targets)
        return 0

    print("=" * 65)
    print(f" Antigravity External Repository Linker ({len(targets)} targets)")
    print("=" * 65)

    stats: dict[str, int] = {}
    for t in targets:
        code, text = link_repo(t, dry_run=args.dry_run)
        stats[code] = stats.get(code, 0) + 1
        print(f"[{code:12}] {text}")

    print("-" * 65)
    summary = ", ".join(f"{k}: {v}" for k, v in sorted(stats.items()))
    print(f"Summary: {summary}")
    print("=" * 65)
    return 0


if __name__ == "__main__":
    sys.exit(main())
