# AI Workflow Skills

This directory contains reusable skills for AI-assisted coding. It covers a practical path from repo onboarding and design through execution and branch closeout.

The workflow section below follows the recommended order of use. Optional steps are marked explicitly. Supporting skills come afterward and are used only when the task needs extra help.

## Recommended Workflow

### Step 0 (Optional): `taking-over-projects`

Use this when you are entering an unfamiliar repository and want an evidence-driven understanding before design or planning.

**Example:** "Map this repository for me and write onboarding notes before we change the build pipeline."

### Step 1: `brainstorming`

Use this to turn a rough idea into an approved design before implementation begins.

**Example:** "Help me brainstorm a safer plugin install flow before we start building it."

### Step 1.1 (Optional): `grill-me`

Use this to pressure-test a design and expose weak assumptions before locking the plan.

**Example:** "Grill me on this design until the weak spots and missing decisions are obvious."

### Step 2 (Optional): `using-git-worktrees`

Use this when the next change is risky or isolated enough to benefit from a separate workspace.

**Example:** "Set up a separate worktree for this refactor so we can keep the current branch clean."

### Step 3: `writing-plans`

Use this to turn an approved design into a detailed implementation plan.

**Example:** "Turn this approved design into a concrete implementation plan with file-level tasks."

### Step 3.1 (Optional): `task-packet-planning`

Use this when the plan is too large for one focused session and needs worker-sized execution packets.

**Example:** "Split this implementation plan into small execution packets for focused sessions."

### Step 4: `review-driven-execution`

Use this to execute one ready packet with explicit implementation, spec, and quality checkpoints.

**Example:** "Execute the next ready packet and run the review gates before closing it out."

### Step 5: `finishing-a-development-branch`

Use this to verify finished work and choose the next integration action deliberately.

**Example:** "The work is done. Help me verify it and decide whether to merge, open a PR, or keep the branch."

## Supporting Skills

### `systematic-debugging`

Use this when something fails or behaves unexpectedly and you need root cause analysis before fixing it.

**Example:** "This test started failing after the config change. Debug it systematically before proposing a fix."

### `requesting-code-review`

Use this when preparing a clear review package with scope, evidence, and reviewer focus.

**Example:** "Prepare a review package for this change with the diff boundary and verification evidence."

### `receiving-code-review`

Use this when evaluating review feedback before applying suggested changes.

**Example:** "I got this review feedback. Help me assess which comments to apply and which to push back on."

### `ssh-upload-test`

Use this when validation must happen on a remote machine or environment that is not available locally.

**Example:** "Upload this workspace to the remote server and run the lightest meaningful validation there."

These skills are composable, so a task may use only part of the workflow rather than every step.


## Hints

- Use `brainstorming` even for easy tasks. Use `grill-me` only for complex tasks. These skills help you think and organize.
- Use `using-git-worktrees` if the task is risky or you intend to run multiple tasks in parallel.
- `task-packet-planning` divides a large plan into independent packets with their own context. Executing one packet per session is a practical way to reduce context size and save tokens.
