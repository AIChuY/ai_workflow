---
name: finishing-a-development-branch
description: Use when implementation is complete and you need a structured way to verify the work and choose how to integrate or keep it
---

# Finishing a Development Branch

## Overview

Close out completed work with a clear decision instead of an open-ended "what next?" moment.

**Core principle:** verify first, close out workflow artifacts deliberately, then choose an integration path deliberately.

**Announce at start:** "I'm using the finishing-a-development-branch skill to close out this work."

## The Process

### Step 1: Confirm Packet State if Packets Were Used

If this implementation effort was managed through execution packets, inspect the packet directory's main `README.md` before anything else.

Do not move to branch closeout while any in-scope packet is:

- `ready`
- `in_progress`
- `done_with_concerns`
- `needs_context`
- `blocked`

For packet-managed work, normal closeout should begin only after the packet set is in a closeout-ready state, which usually means all in-scope packets are `completed`.

Branch closeout is not a substitute for resolving packet-state issues.

### Step 2: Verify the Work

Before presenting any closeout options:
- run the relevant test suite
- run any other checks needed to support the claim that the work is ready

If verification fails, stop and fix that before discussing merge or PR options.

### Step 3: Confirm the Context

Figure out:
- current branch
- likely base branch
- whether a worktree is involved

Do not assume any of these if the repo state is unclear.

### Step 4: Identify Workflow Artifacts

Only consider documents from the current git change set. Candidate documents must contain a supported `Document type`, and in this version the supported types are `source_design`, `implementation_plan`, `packet_index`, and `execution_packet`.

Documents outside the current git change set are out of scope. Untyped Markdown documents remain part of the ordinary diff and review flow and do not enter automatic artifact closeout.

### Step 5: Present the Artifact Closeout Proposal

Group every in-scope artifact into one of these buckets:
- `Keep`
- `Extract then delete`
- `Delete`

Every item needs a reason. Every `Extract then delete` item must also name the source artifact, the target durable home, and the preserved information.

Use this exact proposal template:

```text
Artifact closeout proposal

Keep
- <artifact>
  Reason: <why this still matters>

Extract then delete
- <artifact> -> <durable home>
  Preserve: <durable information>
  Reason: <why the source artifact itself should not remain>

Delete
- <artifact>
  Reason: <why it is process-only>
```

Do not extract or delete anything until the user picks one of these paths:

```text
1. Apply this proposal
2. Revise the classifications
3. Inspect a specific artifact first
```

After approval, move durable information to the nearest durable home first. Preferred order is code/tests, then module docs, then specs/architecture docs. If closeout edits a file that needs validation, rerun the affected verification before continuing. If closeout turns into executable logic or behavior changes, stop closeout and return to the implementation loop instead of silently finishing.

### Step 6: Present the Options

Present exactly these four choices:

```text
Implementation complete. What would you like to do?

1. Merge back to <base-branch> locally
2. Push and create a Pull Request
3. Keep the branch as-is
4. Discard this work
```

Keep the prompt concise. Let the user choose.

### Step 7: Only Execute Confirmed Actions

If the user chooses:
- **Merge locally** - confirm the base branch and verify again after merge
- **Push and create a PR** - confirm remote and branch details first
- **Keep as-is** - report the branch and workspace location
- **Discard** - require explicit confirmation before any destructive action

### Step 8: Handle Worktree Cleanup Carefully

If a worktree exists:
- only clean it up after the user chooses an option that makes cleanup appropriate
- never remove it silently

## Red Flags

**Never:**
- use branch closeout to bypass unresolved packet concerns
- offer merge or PR actions before verification
- clean up documents outside the current git change set
- auto-classify ordinary untyped Markdown documents as workflow artifacts
- use closeout to smuggle in new feature work
- delete work without explicit confirmation
- assume a worktree exists
- force-push without an explicit request

**Always:**
- check packet state first when packets were used
- verify before presenting options
- present the artifact closeout proposal before integration choices
- get explicit approval before extraction or deletion
- rerun affected verification when closeout edits need it
- present a bounded set of choices
- require explicit confirmation for destructive cleanup
