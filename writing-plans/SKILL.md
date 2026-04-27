---
name: writing-plans
description: Use when you have an approved design or clear requirements for a multi-step task and want an implementation plan before touching code
---

# Writing Plans

## Overview

Write comprehensive implementation plans that another engineer, future-you, or a controller session can execute without guessing. Document everything they need to know: which files to touch for each task, what code or tests to add, how to verify each step, and where judgment calls have already been resolved. Give them the whole plan as bite-sized tasks. DRY. YAGNI. TDD.

Assume the implementer is capable, but has limited context about this codebase or problem domain. The plan should remove implementation ambiguity rather than restate the request in prettier words.

Treat the plan as the source document for the whole implementation effort, not as the prompt a worker session should execute end to end. If the work spans multiple focused sessions or will be handed to another person or user-managed agent, convert the plan into execution packets before implementation starts.

When packetization is needed, treat the packet directory as the future execution ledger. The plan remains the full map; the packet directory carries execution state.

Implementation plans are execution artifacts. Keep them complete and useful during the effort, but do not assume they belong in the final permanent repository history after finishing.

**Announce at start:** "I'm using the writing-plans skill to create the implementation plan before touching code."

**Save plans to:** `docs/plans/YYYY-MM-DD-<feature-name>.md`
- User preferences for plan location override this default

If the design is still unstable, go back and refine it before planning.

## Scope Check

If the approved design covers multiple independent subsystems, suggest breaking it into separate plans instead of forcing everything into one document. Each plan should produce working, testable software on its own.

If the resulting plan would be too large for one focused implementation session, that is acceptable. The fix is not to make the plan vague - it is to keep the plan complete and use `task-packet-planning` to break execution into worker-sized packets afterward.

## File Structure

Before defining tasks, map out which files will be created or modified and what each one is responsible for. This is where decomposition decisions get locked in.

- Design units with clear boundaries and well-defined interfaces. Each file should have one clear responsibility.
- Prefer smaller, focused files over large ones that do too much.
- Files that change together should usually live together. Split by responsibility, not by technical layer.
- In existing codebases, follow established patterns. If a file you need to touch has grown unwieldy, including a split in the plan is reasonable.
- Capture how the work will be verified before you decompose tasks.
- Call out real sequencing constraints when one task genuinely depends on another. Later packetization depends on honest dependency boundaries.

This structure informs task decomposition. Each task should produce self-contained changes that make sense independently.

## Bite-Sized Task Granularity

Each step is one meaningful action, usually something that can be done in a few minutes:
- "Write the failing test" - step
- "Run it and confirm the failure" - step
- "Add the minimal implementation" - step
- "Re-run verification" - step
- "Record a checkpoint or handoff note" - step

## Plan Document Header

Every plan should start with a header like this unless the user requested a different format:

```markdown
# [Feature Name] Implementation Plan

Document type: implementation_plan

**Goal:** [one sentence describing what this builds]

**Architecture:** [2-3 sentences about the approach]

**Tech Stack:** [key technologies, frameworks, or libraries]

**Verification:** [main commands or checks that prove the work is done]

---
```

## Task Structure

Use checkbox syntax for task tracking and provide explicit file lists and verification steps.

````markdown
### Task N: [Component or behavior]

**Files:**
- Create: `exact/path/to/new_file`
- Modify: `exact/path/to/existing_file`
- Test: `exact/path/to/test_file`

- [ ] **Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

- [ ] **Step 2: Run verification and confirm the expected failure**

Run: `pytest tests/path/test_file.py::test_specific_behavior -v`
Expected: FAIL for the intended reason

- [ ] **Step 3: Add the minimal implementation**

```python
def function(input):
    return expected
```

- [ ] **Step 4: Re-run verification**

Run: `pytest tests/path/test_file.py::test_specific_behavior -v`
Expected: PASS

- [ ] **Step 5: Record the checkpoint**

Run: `git status --short`
Optional: `git add ... && git commit -m "feat: describe change"` if the workflow calls for a commit at this boundary
Expected: the scoped change is captured clearly enough for the next task or handoff
````

## No Placeholders

Every step must contain the actual content an implementer needs. These are plan failures - never write them:
- `TBD`, `TODO`, `implement later`, or `fill in details`
- "Add appropriate error handling" / "add validation" / "handle edge cases" with no concrete shape
- "Write tests for the above" without actual test code or exact test cases
- "Similar to Task N" instead of repeating the needed detail
- Steps that describe what to do without showing how to do it
- References to types, functions, or methods not defined in any task

## Remember

- Exact file paths whenever they are known
- Complete code in code-changing steps when practical; otherwise make the intended change explicit enough that the implementer does not have to improvise
- Exact commands with expected outcomes
- DRY, YAGNI, TDD, and focused task boundaries
- Enough detail that another engineer can execute the plan without getting stuck

## Plan vs. Packet

Keep these separate:

- **Plan** - the full implementation map for the feature or change
- **Execution packet** - a worker-sized slice derived from the plan for one focused session
- **Packet directory** - the persistent ledger that tracks packet readiness, progress, review outcomes, and completion state

Do not try to make the plan itself double as the worker packet. The plan should stay complete even when it is too large for one session. Packetization happens later.
Finishing may later extract durable information from the plan, but the plan itself is not a default `keep` artifact.

## Self-Review

After writing the complete plan, look at the design with fresh eyes and check the plan against it. This is a checklist you can run yourself or hand to another reviewer.

1. **Spec coverage:** Can you point to a task for each requirement or design commitment?
2. **Placeholder scan:** Do any red-flag patterns from "No Placeholders" remain?
3. **Naming consistency:** Do later tasks use the same types, functions, properties, and terminology established earlier?
4. **Verification quality:** Do the listed commands actually prove the claim being made?
5. **Buildability:** Could another engineer follow this plan without getting stuck?

If you find issues, fix them inline. If a requirement has no task, add the task.

You can use `plan-document-reviewer-prompt.md` as a self-review or human review checklist.

## After Saving the Plan

After saving the plan, offer an explicit next-step choice:

> "Plan complete and saved to `<path>`. Next-step options:
>
> 1. Convert it into execution packets
> 2. Hand the full plan to another person for manual use
> 3. Refine the plan further
>
> Which approach do you want?"

For any plan that is likely to exceed one focused work session, recommend option 1 and use `task-packet-planning` next.

If option 1 is chosen, explain that `task-packet-planning` should create:

- a packet directory
- a main `README.md` that acts as the packet index and state ledger
- one packet file per worker-sized slice for detailed execution and review records
