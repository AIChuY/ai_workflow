---
name: review-driven-execution
description: Use when executing a single execution packet and you want explicit implementation, spec-check, and code-quality checkpoints without automatic delegation
---

# Review-Driven Execution

## Overview

This skill executes one execution packet with deliberate review gates. The aim is to separate three questions that often get blurred together:

1. Did we build something?
2. Did we build the right thing?
3. Did we build it well?

This skill also maintains the packet ledger created by `task-packet-planning`. Executing a packet is not complete until the packet file and the packet index have both been updated.

**Core principle:** Implementation, specification compliance, code quality, and state writeback should be checked separately and completed deliberately.

Packet documents and the packet index remain the place where execution status, spec-review findings, and quality-review findings live during the effort. Finishing later decides whether typed packet artifacts should be extracted from or deleted; this skill does not perform that closeout.

## When to Use

Use this when:
- you already have an execution packet or an equivalent worker-sized task
- the packet is ready to run or its dependencies have already been satisfied
- the work should be implemented and reviewed in one focused session
- you want stronger checkpoints than a plain "do the work and move on" loop

Do not use this when:
- you still need design work
- the packet is incomplete or ambiguous
- the packet is not ready because its `Depends on` requirements are still unmet
- you were only given the full plan and not a worker-sized slice
- the task is so small that a separate review loop would add more cost than value

If all you have is the full plan, use `task-packet-planning` first unless the plan is genuinely small enough to behave like one packet.

## Per-Packet Loop

For one packet:
1. confirm the packet is ready by checking `Depends on`, `Ready when`, and `Wave`
2. mark the packet `in_progress` in the packet `README.md` and in the packet file before implementation starts
3. prepare an execution packet using `implementer-prompt.md`
4. implement the packet and run the planned verification
5. write the implementation result into the packet file's `Execution Record`
6. run the specification compliance check using `spec-reviewer-prompt.md`
7. fix any compliance gaps
8. write the spec review result into the packet file's `Review Record`
9. run the code quality check using `code-quality-reviewer-prompt.md`
10. fix any quality issues
11. write the quality review result into the packet file's `Review Record`
12. update the packet's final status in both the packet file and the packet `README.md`

You may run every phase yourself, or hand any phase to another person or user-managed agent if the user wants that. The important part is to keep the phases distinct.

## Explicit Handoff Rule

If anyone other than you should run a phase, stop and ask explicitly:

> "This packet is ready for the [implementation / specification compliance / code quality] phase. Do you want me to:
>
> 1. run this phase in this session
> 2. package it for another person
> 3. package it for a user-managed agent
>
> Which handoff do you want?"

Do not switch workers implicitly between phases.

## Statuses

Use these statuses in your notes or handoff:
- **DONE** - implemented, verified, and passed both checks
- **DONE_WITH_CONCERNS** - completed, but risks remain that the user should review
- **NEEDS_CONTEXT** - missing requirements or repo context prevent safe progress
- **BLOCKED** - cannot proceed without a larger decision or external help

Never hide uncertainty inside a "done" report.

If a packet ends in `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, or `BLOCKED`, stop and ask for user intervention before continuing.

## Ledger Writeback Rules

Map execution results into packet-ledger states like this:

- `DONE` -> `completed`
- `DONE_WITH_CONCERNS` -> `done_with_concerns`
- `NEEDS_CONTEXT` -> `needs_context`
- `BLOCKED` -> `blocked`

At the start of execution:

- verify the packet currently shows `ready`
- change it to `in_progress` in the packet `README.md`
- update the packet file's `Status` and `Execution Record` start time

At the end of execution:

- write the implementation summary, verification evidence, and concerns into the packet file
- write the spec review outcome into the packet file
- write the quality review outcome into the packet file
- update the packet file's `Final Status`
- copy the resulting ledger status, last update, and short result summary into the packet `README.md`

Do not leave the detailed packet file updated while the main packet `README.md` still shows stale state, or the reverse.

## Dependency Unlock Rule

After a packet reaches a final state, inspect downstream packets that depend on it.

- If the current packet is `completed`, and a downstream packet's hard prerequisites are now all `completed`, promote that downstream packet from `blocked` to `ready` in both the packet `README.md` and the downstream packet file.
- If the current packet is `done_with_concerns`, `needs_context`, or `blocked`, do not unlock downstream packets.
- If you are unsure whether a dependent packet should become ready because the dependency graph is unclear, stop and ask instead of guessing.

## Templates In This Directory

- `implementer-prompt.md` - execution packet template
- `spec-reviewer-prompt.md` - specification compliance checklist
- `code-quality-reviewer-prompt.md` - code quality checklist

Use them as:
- self-review checklists
- handoff templates for another person
- prompts for a user-managed external agent

Do not assume any automatic delegation tool exists.

## Red Flags

**Never:**
- begin execution without first marking the packet `in_progress`
- mark a packet complete before the specification check
- skip the quality check because the code "looks fine"
- move to the next packet with known open issues
- hide scope changes inside implementation
- assume another worker will catch your mistakes later
- treat chat-only summaries as a substitute for packet file and index updates
- let `done_with_concerns` unlock downstream packets

## Related Skills

Useful companions:
- `writing-plans` for plan creation
- `task-packet-planning` for turning a full plan into worker-sized packets
- `finishing-a-development-branch` after all packets are complete, to verify the work and close out typed packet artifacts
- `requesting-code-review` if you want a full review package after a milestone
