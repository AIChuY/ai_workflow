---
name: using-git-worktrees
description: Use when you need an isolated workspace for parallel changes, risky work, or long-running branches without switching the current checkout
---

# Using Git Worktrees

## Overview

Git worktrees create isolated workspaces that share one repository history while letting you keep multiple branches checked out at once.

**Core principle:** use worktrees when isolation reduces confusion. Do not create them by default when a simple branch is enough.

If the work started with explicit design or planning, let that design work settle first. Use a worktree when isolation will help the approved implementation effort, not as a default prerequisite for brainstorming.

## When to Use

Good reasons to use a worktree:
- you are handling multiple changes in parallel
- you need to keep a stable branch open while exploring a risky change
- you are working on a hotfix without disturbing an in-progress feature
- you want separate terminals, editors, or dev servers per branch

Do not assume a worktree is required. Ask first if the user actually wants the extra isolation.

## Directory Selection

Preferred order:
1. `.worktrees/`
2. `worktrees/`
3. a user-confirmed global directory such as `~/.codex-skill-data/worktrees/<project-name>/`

If no project convention exists, ask before creating one.

## Safety Checks

For project-local worktrees:
- verify the directory is ignored by git
- if it is not ignored, fix that before creating the worktree

Why this matters:
- otherwise worktree contents can pollute git status

## Suggested Creation Steps

If isolation is chosen, create the worktree before the first repository-resident implementation artifact or code change in that isolated line of work. Repository-resident implementation artifacts include formal design documents that are meant to move forward with implementation, not just code files.

1. Choose the target directory
2. Confirm the branch name
3. Create the worktree
4. Run project setup if needed
5. Verify the baseline tests or checks

If the baseline is already failing, surface that before new work begins.

## Optional Setup Commands

```bash
# Node.js
if [ -f package.json ]; then npm install; fi

# Rust
if [ -f Cargo.toml ]; then cargo build; fi

# Python
if [ -f requirements.txt ]; then pip install -r requirements.txt; fi
if [ -f pyproject.toml ]; then poetry install; fi

# Go
if [ -f go.mod ]; then go mod download; fi
```

Use only the commands that fit the project, and only after the user agrees to create the worktree.

## Red Flags

**Never:**
- create a project-local worktree without checking ignore rules
- proceed silently when baseline tests are already failing
- assume the user wants a worktree just because the project is large

**Always:**
- explain why a worktree would help
- confirm before creating or cleaning one up
- verify the workspace is usable before starting implementation
