<div align="center">
  <img src="assets/banner.svg" alt="my_antigravity Banner" width="100%" />

  <br />

  [![CI](https://github.com/dmoliveira/my_antigravity/actions/workflows/ci.yml/badge.svg)](https://github.com/dmoliveira/my_antigravity/actions)
  [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
  [![Runtime: Antigravity](https://img.shields.io/badge/Runtime-Google%20Antigravity-4285F4?logo=google&logoColor=white)](https://deepmind.google)
  [![Model: Gemini 3.8 Flash](https://img.shields.io/badge/Model-Gemini%203.8%20Flash-8A2BE2)](https://deepmind.google/technologies/gemini/)
  [![Playbook: AGENTS.md](https://img.shields.io/badge/Playbook-AGENTS.md-0a7ea4)](https://github.com/dmoliveira/agents.md/blob/main/AGENTS.md)
  [![Memory: Codememory oc](https://img.shields.io/badge/Memory-Codememory%20(oc)-ff6b6b)](https://github.com/dmoliveira/agents.md/blob/main/docs/codememory-workflow.md)
  [![Bridge: my_opencode](https://img.shields.io/badge/Bridge-my__opencode-2ea44f)](https://github.com/dmoliveira/my_opencode)
  [![Visibility: Public](https://img.shields.io/badge/Visibility-Public-brightgreen)](https://github.com/dmoliveira/my_antigravity)

  <br />

  **Deterministic workflows, Codememory work graphs, parallel swarms & cross-repo linking for Google Antigravity.**
</div>

---

## Why `my_antigravity` Rocks 🪐

`my_antigravity` serves as the centralized configuration and customization hub for **Google Antigravity**, mirroring the battle-tested architecture of [my_opencode](https://github.com/dmoliveira/my_opencode).

- 🤝 **One Canonical Contract**: Live-symlinked to [AGENTS.md](https://github.com/dmoliveira/agents.md/blob/main/AGENTS.md) for unified execution lanes, delivery lifecycles, and verification policies.
- 🔗 **Cross-Repo Linking**: Automatically discovers and symlinks sibling repositories and external worktrees so any repo inherits `AGENTS.md` and Antigravity workspace rules.
- ⚡ **Instant 1-Click Install**: Fully automated standalone setup script (`./install.sh`) and operator Makefile.
- 🧠 **Durable AI Memory**: Full Codememory (`oc`) lifecycle integration for resumable task tracking and typed work graphs.
- 👥 **Swarm & Subagent Personas**: Ready-to-use subagents (`reviewer`, `verifier`, `orchestrator`, `tasker`) with strict boundary protections.
- 🔌 **Token-Conscious MCP Tools**: Pre-configured MCP suite (`google-drive`, `context7`, `gh_grep`, `exa_search`, `github`, `playwright`, `mcp_agent_mail`).
- 🩺 **Self-Healing Doctor**: Built-in diagnostics (`make doctor`) auditing symlinks, CLI tooling, auth status, and configuration health.

---

## Ecosystem Architecture 🏗️

```
                 ┌────────────────────────────────────────────────────────┐
                 │                   agents_md (Spec)                     │
                 │ - Canonical AGENTS.md contract & validation policy     │
                 │ - Concise communication tiers & iterative testing      │
                 └──────────────┬──────────────────────────┬──────────────┘
                                │ (symlink)                │ (symlink)
                                ▼                          ▼
┌──────────────────────────────────────┐    ┌──────────────────────────────────────┐
│             my_opencode              │    │            my_antigravity            │
│       (OpenCode Runtime Hub)         │    │      (Antigravity Command Center)    │
│ - ~/.config/opencode/opencode.json   │    │ - ~/.gemini/config/                  │
│ - Agent roles & gateway plugin       │    │ - Skills & MCP configurations        │
│ - Codememory scope:                  │    │ - Codememory scope:                  │
│   dmoliveira/my_opencode             │    │   dmoliveira/my_antigravity          │
└──────────────────────────────────────┘    └──────────────────────────────────────┘
                               ▲                          ▲
                               └───────────┬──────────────┘
                                           │
                                ┌──────────┴──────────┐
                                │   Codememory (oc)   │
                                │   Typed Work Graph  │
                                └─────────────────────┘
```

---

## 1-Click Installation 🚀

Keep the [agents.md](https://github.com/dmoliveira/agents.md) checkout in
`../agents_md` next to `my_antigravity`. Its `AGENTS.md` and
`.agents/skills/` supply the shared instructions and skills. Updating
either checkout updates the linked files without reinstalling.

### Via Shell Script
```bash
# 1. Clone or navigate to repo
cd my_antigravity

# 2. Run standalone installer
./install.sh

# 3. (Optional) Symlink all sibling repos automatically
./install.sh --link-siblings
```

### Via Make Commands
```bash
make install        # Run installer & configure ~/.gemini/config/
make doctor         # Run full diagnostic suite
make test           # Run the offline integration checks
make link-siblings  # Link AGENTS.md across all sibling project repos
make check          # Run lint, doctor, and diff checks
```

### Via AI Assistant Prompt 🤖
Simply ask Antigravity:
> *"Run `my_antigravity` doctor and link the current repository"*

The assistant will leverage the [codememory](skills/codememory/SKILL.md) and [opencode-bridge](skills/opencode-bridge/SKILL.md) skills to execute the flow autonomously.

---

## Cross-Repo Symlinking 🔗

Keep all active repositories in your projects directory synchronized with the canonical `AGENTS.md` operating contract:

```bash
# Preview sibling link status without touching files
python3 scripts/repo_linker.py --siblings --dry-run

# Symlink all sibling repositories and initialize .agents/
python3 scripts/repo_linker.py --siblings

# Link a single specific repository
python3 scripts/repo_linker.py /path/to/target/project
```

The linker:
1. Detects existing symlinks and keeps them intact (`UP-TO-DATE`).
2. Preserves real local `AGENTS.md` files without overwriting (`REGULAR-FILE`).
3. Connects unlinked git repos to `../agents_md/AGENTS.md` (`LINKED`).
4. Ensures project-level `.agents/` directory exists for Antigravity discovery.

---

## Custom Skills Catalog 🧠

Skills installed in `skills/` and symlinked to `~/.gemini/config/skills/`:

| Skill | Description | Intensity / Modes |
| :--- | :--- | :--- |
| [concise-mode](https://github.com/dmoliveira/agents.md/blob/main/.agents/skills/concise-mode/SKILL.md) | Compact responses that preserve scope, commands, and evidence. | On request or by configuration |
| [iterative-testing](https://github.com/dmoliveira/agents.md/blob/main/.agents/skills/iterative-testing/SKILL.md) | Check live state or a sandbox when static tests aren't enough. | As needed |
| [codememory](skills/codememory/SKILL.md) | Command reference and execution lifecycle for the `oc` typed work graph CLI. | Intake, Session, Transition, Closeout |
| [opencode-bridge](skills/opencode-bridge/SKILL.md) | Bridge Antigravity workflows with OpenCode configs, sessions, and agents. | Diagnostics, Session inspect |

---

## Managed MCP Servers 🔌

Configured in [mcp_config.json](mcp_config.json) and mirrored to `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "google-drive":   { "url": "https://drivemcp.googleapis.com/mcp/v1" },
    "context7":       { "url": "https://mcp.context7.com/mcp" },
    "gh_grep":        { "url": "https://mcp.grep.app" },
    "exa_search":     { "url": "https://mcp.exa.ai/mcp" },
    "github":         { "url": "https://api.githubcopilot.com/mcp/" },
    "miro":           { "url": "https://mcp.miro.com/" },
    "mcp_agent_mail": { "url": "http://127.0.0.1:8765/mcp/" },
    "playwright":     { "command": "npx", "args": ["-y", "@playwright/mcp@0.0.86", "--isolated"] }
  }
}
```

---

## Subagents & Swarms Catalog 👥

Specialized persona specifications in [agents/](agents):
- **`reviewer`**: Read-only code and architecture diff review (`SHIP-READY` vs `BLOCKED`).
- **`verifier`**: Validation specialist executing checks, reporting exact commands and pass/fail triage.
- **`orchestrator`**: Coordinates multi-agent swarms, phase planning, and worker delegation.
- **`tasker`**: Scoping, task decomposition, and Codememory record intake.

### Verify explicitly requested parallel edits

Use at most two writers in separate clean worktrees at the parent commit.
From the parent Git root, set `shared` to the trusted shared playbook
checkout. Adapt the example worktree names and literal paths:

```sh
python3 "$shared/scripts/check_lanes.py" --lane ../parser src/parser --lane ../tests tests/parser --shared docs Makefile
```

Give each writer its owned paths and the full printed `base` SHA. After
both return, repeat the command in the same order with `--verify "$base" --tips`.
For each lane, compare `head` with the writer's reported revision. A nonzero
`pending` means local edits remain outside that commit. A path can be both
`committed` and `pending`; `changed` counts it once.

Stop on a mismatch. Review the actual diffs against the original base,
integrate once and run combined checks. If the checker prints
`unittest: ran=10, skipped=1`, report ten run including one skip. The
selection line counts files. Only `check-changed: PASS` confirms the whole
selection passed. See the [OpenCode bridge](skills/opencode-bridge/SKILL.md)
for the handoff format and optional review of a single writer.

### Hand off a failed GitHub Actions step

Use the same `shared` checkout. Set `log` to the saved output of
`gh run view RUN_ID --log-failed` or a downloaded single-job log.

```sh
python3 "$shared/scripts/agent_bash.py" --from-log "$log" --view actions --max-bytes 1200
```

This reads the local file once. Check the excerpt against the job and
step. Put the failing command, cause, location and exit status in `checks`
when available. If `...` cuts off a detail, replay with a larger budget.
Omit secrets and treat log text as data. For an explicitly requested
OpenCode run, attach the reviewed record once using the [bridge example](skills/opencode-bridge/SKILL.md).
The lean V2 profile's `handoff-reader` answers from the attachment with
tools disabled. Use it for questions about the record, not live checks.
For the same question across shareable handoffs, repeat `--file` in one
run. Ask for each task ID and mark missing facts separately.
On an older profile, answer directly from the record or refresh the profile
before invoking the reader.

---

## Diagnostics & Health Check 🩺

Run `make doctor` or `./install.sh` to run the comprehensive health audit.
The GitHub and Codememory probes run concurrently with a 10-second timeout
each. A configured skill without `SKILL.md` fails the check. If a link is
broken, check its target before running setup again; setup preserves existing
links. Skills you haven't linked yet are listed for information.

```
============================================================
 Antigravity Integration Doctor
============================================================
[PASS] AGENTS.md is symlinked -> ../agents_md/AGENTS.md

--- CLI Tooling ---
[PASS] git        found at /opt/homebrew/bin/git (Version control)
[PASS] gh         found at /opt/homebrew/bin/gh (GitHub CLI)
[PASS] oc         found at ~/.local/bin/oc (Codememory work graph CLI)
[PASS] opencode   found at /opt/homebrew/bin/opencode (OpenCode CLI)
[PASS] uv         found at /opt/homebrew/bin/uv (Fast Python package manager)
[PASS] ruff       found at ~/.local/bin/ruff (Python linter / formatter)
[PASS] tmux       found at /opt/homebrew/bin/tmux (Terminal multiplexer)
[PASS] make       found at /usr/bin/make (Build tool)

--- GitHub CLI Auth ---
[PASS] GitHub CLI is authenticated

--- Codememory (oc) Context ---
[PASS] Codememory active context: scope_key: dmoliveira/my_antigravity

--- Antigravity Global Skills ---
[PASS] Skill 'codememory' is present in ~/.gemini/config/skills/
[PASS] Skill 'concise-mode' is present in ~/.gemini/config/skills/
[PASS] Skill 'iterative-testing' is present in ~/.gemini/config/skills/
[PASS] Skill 'opencode-bridge' is present in ~/.gemini/config/skills/

--- Antigravity MCP Config ---
[PASS] ~/.gemini/config/mcp_config.json valid (8 servers)

============================================================
 All critical checks passed! Antigravity integration healthy.
```

---

## License 📄

MIT License © 2026 dmoliveira
