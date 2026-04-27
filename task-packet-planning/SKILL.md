---
name: task-packet-planning
description: Use when you have a written implementation plan and need worker-sized execution packets for sequential or parallel handoff without overloading a single session
---

# Task Packet Planning

## Overview

Turn a full implementation plan into worker-sized execution packets.

The controller reads the whole plan once, analyzes dependencies, and produces focused packets plus recommended execution waves. Workers should receive one packet at a time, not the full plan.

The packet directory is also the execution ledger for the current effort. It should be possible to understand what is ready, what is blocked, what was completed, and why by reading the packet directory alone.

Packet documents and the packet index are process artifacts. They exist to drive execution and review during the effort, and finishing decides later whether any durable information should be extracted before those packet artifacts are deleted.

**Core principle:** full context belongs with the controller; execution context belongs with the packet; execution state belongs in the packet directory.

**Announce at start:** "I'm using the task-packet-planning skill to break this plan into execution packets."

## When to Use

Use this when:
- the plan contains multiple tasks or milestones
- one execution session would likely accumulate too much context
- the work will be handed to another person or a user-managed agent
- you want explicit ready order, dependency edges, or execution waves

Do not use this when:
- the work is truly tiny and already fits in one focused session
- the plan is still ambiguous or unstable
- there are unresolved design questions that should be fixed in the plan first

## The Process

### Step 1: Load the Plan Once

1. Read the plan file
2. Map the tasks, dependencies, and verification points
3. Identify which tasks are tightly coupled and which can stand alone

Do this once in the controller session. Do not expect worker sessions to reconstruct the whole plan later.

### Step 2: Define Packet Boundaries

Create packets around execution reality, not document headings.

A good packet usually has:
- one clear goal
- one primary verification path
- limited file surface area, usually 1-3 files
- no unresolved design decisions
- enough context to work without reopening the full plan

Split or regroup tasks until each packet is small enough for one focused worker session.

### Step 3: Derive Dependencies and Waves

For each packet, assign:
- **Depends on** - only true hard prerequisites
- **Wave** - the recommended execution layer once dependencies and soft coupling are considered

Use these rules:
- If Packet B cannot begin until Packet A is `completed`, add `Depends on: P01`
- If two packets have no hard dependency but should not run in parallel because they share files, verification, or assumptions, keep `Depends on` clean and place them in different waves
- If two packets are both ready and genuinely independent, they may share the same wave

Do not invent fake dependencies just to express scheduling caution. Use `wave` for recommended dispatch order and `depends_on` for hard prerequisites.

### Step 4: Write the Packet Index

Create a packet index alongside the plan or in a sibling packet directory.

The index lives in the packet directory's main `README.md` and acts as the collection-level state ledger. It should list:
- packet IDs
- packet titles
- dependencies
- waves
- ready state criteria
- current status
- last update
- result summary
- the file path for each packet document

The packet index participates in typed artifact closeout as `Document type: packet_index`, alongside the packet documents it tracks.

Use this structure:

````markdown
# Packet Index: [feature name]

Document type: packet_index

**Source plan:** `docs/plans/...`

| Packet | Goal | Depends on | Wave | Status | Last update | Result summary | File |
|--------|------|------------|------|--------|-------------|----------------|------|
| P01 | [short goal] | none | 1 | ready | [date or `not started`] | [blank or short note] | `docs/packets/.../P01-...md` |
| P02 | [short goal] | P01 | 2 | blocked | [date or `not started`] | waiting on P01 | `docs/packets/.../P02-...md` |

## Wave Notes

- **Wave 1:** packets safe to start immediately
- **Wave 2+:** packets that become ready after their dependencies or earlier waves finish

## Readiness Rules

- A packet is **ready** when all `Depends on` packets are `completed`
- A packet may still be placed in a later `Wave` when soft coupling makes same-wave execution risky

## Status Legend

- `ready` - packet may be started now
- `in_progress` - packet is currently being executed
- `completed` - implementation, verification, spec check, and quality check all passed
- `done_with_concerns` - packet landed work, but user review is required before downstream work may proceed
- `needs_context` - packet cannot proceed safely without more context
- `blocked` - packet cannot start yet because a dependency or external condition is unresolved
````

### Step 5: Write One File Per Packet

Each packet should be self-contained enough for a worker to execute without reading the full plan.

Use this structure:

````markdown
# Packet P01: [short title]

Document type: execution_packet

**Source plan:** `docs/plans/...`
**Goal:** [one sentence]
**Ready when:** [what must already be true]
**Depends on:** [packet IDs or `none`]
**Wave:** [1, 2, 3...]
**Status:** [initially `ready` or `blocked`]

**Read first:**
- `path/to/file`
- `path/to/test`

**Files expected to change:**
- `path/to/file`
- `path/to/test`

**In scope:**
- [bounded change]

**Out of scope:**
- [explicitly excluded work]

**Implementation steps:**
1. [focused step]
2. [focused step]
3. [focused step]

**Verification:**
- Run: `exact command`
- Expect: [specific result]

**Spec review focus:**
- [what must be true before moving on]

**Quality review focus:**
- [key maintainability or correctness concerns]

**Return with:**
- status
- files changed
- verification run
- open concerns

**Stop and escalate when:**
- the work appears to require unrelated files
- the packet conflicts with existing design decisions
- the packet needs broad plan context to continue

## Execution Record

- **Started:** [timestamp or `not started`]
- **Finished:** [timestamp or `not finished`]
- **Status returned:** [DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED]
- **Result summary:** [2-4 sentence summary suitable for the index]
- **Files changed:** [list]
- **Verification run:** [commands and results]
- **Open concerns:** [list or `none`]

## Review Record

### Spec Review

- **Assessment:** [Spec compliant | Issues found]
- **Findings:** [list]
- **Required fixes before completion:** [list or `none`]

### Quality Review

- **Strengths:** [list]
- **Issues:** [Critical | Important | Minor, or `none`]
- **Assessment:** [Ready to move on | Fix issues first]

## Final Status

- **Ledger status:** [ready | in_progress | completed | done_with_concerns | needs_context | blocked]
- **Last updated:** [timestamp]
- **Notes for next packet:** [what downstream work must know, or `none`]
````

### Step 6: Initialize and Maintain Packet State

When the packet set is first created:

- initialize packets with no hard prerequisites as `ready`
- initialize packets with unresolved hard prerequisites as `blocked`
- leave `in_progress` only for actively running work; it is never an initial state

The packet directory is a two-level ledger:

- the main `README.md` is the collection-level source of truth for packet status and readiness
- each `Pxx-*.md` file is the detailed record for that packet's execution and review history

Whenever packet status changes, update both places in the same session. Do not treat the packet file as optional notes that can drift from the index.

Dependency unlock rules:

- only `completed` packets unlock downstream hard dependencies
- `done_with_concerns` does not unlock downstream packets
- `needs_context` and `blocked` do not unlock downstream packets
- if all hard prerequisites for a downstream packet are now `completed`, update that downstream packet from `blocked` to `ready` in both the index and the packet file

### Step 7: Choose the Next Step Deliberately

After packetization, offer the next-step choice explicitly:

> "Packet set ready. Next-step options:
>
> 1. Execute the next ready packet
> 2. Review or refine packet boundaries and wave assignments
> 3. Hand the packet set to another person or user-managed agent
>
> Which approach do you want?"

Use `review-driven-execution` to run one ready packet at a time.

## Packet Sizing Rules

If a worker session would need the full plan to understand the work, the packet is too large or too vague.

Prefer packets that:
- take roughly 15-30 minutes of focused work
- touch a small, coherent slice of the codebase
- have one main correctness check
- can be reviewed without opening unrelated plan sections

Split the packet when:
- it contains multiple independent goals
- implementation and verification naturally separate into distinct stages
- the file surface keeps expanding
- the worker would need broad architectural rediscovery

## Dependency and Wave Semantics

Keep these distinct:

- **Depends on** - hard prerequisite; this packet should not begin until those packets are `completed`
- **Wave** - recommended scheduling layer after considering shared files, overlapping verification, and soft coupling

Examples:
- Two packets touching different files with no overlap may both be `Wave: 1`
- Two packets with `Depends on: none` may still belong in different waves if they share one file or would create merge churn
- A later packet may be `Wave: 3` because it depends on `P01` and `P02`, even if it touches a different file

## Common Mistakes

**Too large:** one packet covers a whole subsystem

**Better:** one packet lands one bounded behavior or one cohesive refactor slice

**Too vague:** "implement parser improvements"

**Better:** "add invalid-header tests and minimal parser fix for empty header input"

**Too dependent on the plan:** packet says "do Task 7"

**Better:** restate the goal, files, constraints, and verification directly in the packet

**Fake dependency:** Packet B depends on Packet A only because running them together feels risky

**Better:** keep `Depends on` clean and move Packet B to a later wave if the concern is soft coupling rather than a true prerequisite

## Red Flags

**Never:**
- hand the full plan to a worker by default
- create packets with unresolved design questions
- assume packet boundaries are the same as section headings
- use `Depends on` as a catch-all for every kind of execution caution
- hide required context in another document without linking it under `Read first`
- create a packet set without a main `README.md` ledger
- let packet status live only in chat history instead of the packet directory
- treat `done_with_concerns` as good enough to unlock downstream work

## Related Skills

Useful companions:
- `writing-plans` for creating the source plan
- `review-driven-execution` for executing one packet
- `finishing-a-development-branch` after all packets are complete
