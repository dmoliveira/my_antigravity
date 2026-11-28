---
name: opencode-bridge
description: >-
  Bridge Antigravity workflows with OpenCode runtime configurations, sessions, and diagnostics.
  Use when coordinating between Antigravity and OpenCode or inspecting shared configs.
---

# OpenCode Bridge Workflow for Antigravity

This skill provides integration patterns between Antigravity and the OpenCode runtime hub (`my_opencode`).

## Key Locations

- OpenCode Config: `~/.config/opencode/opencode.json` (symlinked to `my_opencode/opencode.json`)
- Local Repo Hub: `../my_opencode` (or sibling checkout)
- Agent Specifications: `../my_opencode/agent/`
- Runtime Sessions: `~/.config/opencode/sessions/`

## Health & Diagnostics

To verify OpenCode environment health:
```bash
python3 ../my_opencode/scripts/doctor_command.py
python3 ../my_opencode/scripts/opencode_version_probe.py
```

## Shared Agent Roles

When spawning Antigravity swarms or subagents, inherit the specialized personas established in `my_opencode`:
- `tasker`: Scopes and decomposes incoming requests into atomic units.
- `orchestrator`: Sequences multi-file delivery slices.
- `reviewer`: Read-only code and architecture diff review.
- `verifier`: Executes live-state tests, lint suites, and behavioral validation.
