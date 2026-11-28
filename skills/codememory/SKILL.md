---
name: codememory
description: >-
  Manage durable AI task and session execution state using the Codememory (oc) work graph CLI.
  Use when starting tasks, resuming execution context, recording transitions, or closing delivery slices.
---

# Codememory (`oc`) Workflow for Antigravity

Codememory provides typed, durable task and session memory across AI execution lifecycles, replacing ad-hoc todo lists with an auditable work graph.

## Binary Location

- Executable: `oc` (typically installed at `~/.local/bin/oc`)
- Path invocation: Ensure `PATH="$HOME/.local/bin:$PATH"` is present when executing commands if `oc` is not on standard system PATH.

## Required Startup Flow

Before meaningful implementation or delivery work begins:

1. **Check Current Worktree Context**:
   ```bash
   oc current
   ```
2. **Review Next & Ready Work**:
   ```bash
   oc next --scope <scope_key> --limit 5
   oc queue --scope <scope_key> --limit 10
   ```
3. **Resume Existing Task** (if resuming):
   ```bash
   oc resume --scope <scope_key> --task <task_id>
   ```

## Task Lifecycle Operations

### 1. Create a Scoped Task
```bash
oc add task "<Title of task>" --scope <scope_key> [--priority P2] [--kind chore|feature|fix]
```

### 2. Transition Task Status
Status values: `not-started`, `doing`, `blocked`, `done`, `failed`, `canceled`.
*Note: A `--reason` is required when transitioning.*
```bash
oc transition --reason "<explanation>" <task_id> doing
oc transition --reason "<blocker description>" <task_id> blocked
```

### 3. Record Session & Events
```bash
oc add session "Session title" --worktree .
oc event --task <task_id> "Progress update note"
```

### 4. Closeout Task & Session
```bash
oc done <task_id>
oc end-session --outcome "Completed and validated slice"
```

## Error & Outage Fallback

If `oc` encounters a database lock or is unavailable:
1. Document the fallback state locally in markdown under `docs/plan/`.
2. Do not block implementation solely on memory storage failure; report via `BLOCKER:`, `EVIDENCE:`, `NEXT:` if state integrity is compromised.
