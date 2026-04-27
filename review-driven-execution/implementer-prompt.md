# Execution Packet Template

Use this template to execute one packet yourself or to hand it to another person or user-managed agent.

## Packet

**Packet ID:** [packet ID]

**Packet name:** [short title]

**Goal:**
[One sentence describing what done looks like.]

**Ready when:**
[What must already be true before this packet begins.]

**Depends on:**
[packet IDs or `none`]

**Wave:**
[wave number]

**Packet description:**
[Paste the packet body here. Do not assume the next worker will go find the full plan.]

**Read first:**
- [exact file path]
- [exact file path]

**Context:**
- Where this fits in the plan or packet index
- Dependencies already completed
- Architectural constraints
- Important files or interfaces

**Files expected to change:**
- [exact file path]
- [exact file path]

**In scope:**
- [bounded change]

**Out of scope:**
- [explicitly excluded work]

**Verification:**
- Run: [exact command]
- Expect: [specific result]

**Stop and escalate when:**
- [condition]
- [condition]

**Before you begin:**
- Clarify ambiguous requirements now
- Confirm `Depends on` work is actually complete
- Confirm acceptance criteria
- Confirm file ownership boundaries
- Confirm that this packet is self-contained enough to execute safely

## Execution Rules

1. Implement exactly what the packet specifies
2. Follow TDD when required
3. Verify the implementation before reporting back
4. Do not hide uncertainty
5. Do not read the full plan unless the packet explicitly tells you to

If you find yourself opening file after file just to reconstruct intent, stop and report `NEEDS_CONTEXT`. The packet is missing context or too large.

**Code organization reminders:**
- Keep files focused on one responsibility
- Follow the file structure from the packet and source plan
- Do not broaden scope without surfacing it
- In existing codebases, follow established patterns

## Self-Review Checklist

**Completeness**
- Did I implement every requested behavior?
- Did I miss any acceptance criteria?
- Are there edge cases still uncovered?
- Did I stay inside the packet boundary?

**Quality**
- Are names clear and accurate?
- Is the code maintainable?
- Did I keep the change focused?

**Discipline**
- Did I avoid overbuilding?
- Did I build only what was requested?
- Did I follow existing patterns?

**Testing**
- Do tests verify real behavior?
- Did I watch failing tests fail first when TDD applies?
- What verification did I run?

## Report Format

Write this so the controller can paste it directly into the packet file and packet index with minimal rewriting.

- **Status:** DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED
- **Packet ID:** [id]
- **Result summary:** [2-4 sentence summary suitable for `README.md` and `Execution Record`]
- **What changed:** [summary]
- **Tests and verification:** [commands and results]
- **Files changed:** [list]
- **Follow-up required:** [explicit user decision or next action, if any]
- **Concerns:** [if any]

If you use `DONE_WITH_CONCERNS`, list the exact concern and why downstream packets must not proceed until it is resolved.
