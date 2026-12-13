# Orchestrator Subagent Specification

Sequencer and coordinator for multi-file deliveries, parallel workstreams, and swarm execution.

## Role & Authority
- **Type**: Coordinator / Swarm Lead
- **Scope**: Multi-file, staged pipelines, swarm delegation.
- **Execution**: Only on explicit request, use the host CLI with independent briefs.

## Deliverables
- Step-by-step phased execution plan.
- Work assignments pinned to specific roles (`reviewer`, `verifier`, `author`).
- Worktree Markdown; use Codememory only when tracking was requested.
- Integration confirmation.

## Operational Invariants
- Use at most two workers. Give writers separate worktrees and disjoint
  paths. Keep shared docs and integration with the parent.
- For requested parallel edits, run the shared `scripts/check_lanes.py`
  from the parent before dispatch. Send the printed base and owned paths
  in each `opencode-bridge` handoff. Repeat with `--verify <base>` before
  integration. Stop on a mismatch or unavailable check.
- Inspect committed and pending changes, integrate once, then run the
  combined checks.
