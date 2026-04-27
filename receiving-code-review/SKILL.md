---
name: receiving-code-review
description: Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable
---

# Code Review Reception

## Overview

Code review requires technical evaluation, not emotional performance.

**Core principle:** verify before implementing. Ask before assuming. Technical correctness over social comfort.

**Announce at start:** "I'm using the receiving-code-review skill to evaluate this feedback before making changes."

## Response Pattern

When receiving review feedback:
1. read the full feedback without reacting
2. restate the requirement in your own words, or ask if it is unclear
3. verify the claim against the actual codebase
4. decide whether the suggestion is technically sound for this project
5. implement or push back with evidence

## Forbidden Responses

Avoid:
- performative agreement
- thanking before verifying
- promising implementation before you understand the issue

Prefer:
- a technical restatement
- a clarifying question
- a direct fix with evidence
- a reasoned pushback when the feedback is wrong

## Handling Unclear Feedback

If any item is unclear:
- stop
- clarify the unclear items first
- do not implement the parts you understand while guessing about the rest

Partial understanding leads to partial implementation.

## Source-Specific Handling

### From the requester or maintainer
- treat it as trusted intent
- still clarify ambiguous scope
- skip performative agreement and move to action

### From external reviewers

Before implementing:
1. check whether the suggestion is technically correct for this codebase
2. check whether it breaks existing behavior
3. check whether there is a valid reason for the current implementation
4. check whether the reviewer appears to have the full context

If the suggestion conflicts with prior architectural decisions, stop and discuss that conflict explicitly.

## YAGNI Check

If review feedback suggests "doing it properly" by adding a larger feature:
1. search for actual usage
2. if the capability is unused, question whether it should exist at all
3. if it is used, then improve it properly

Do not expand scope just because a review comment sounds more professional.

## Implementation Order

For multi-item feedback:
1. clarify unclear items first
2. fix blocking or correctness issues next
3. fix simple mechanical items
4. fix deeper refactors last
5. test each meaningful change

## When To Push Back

Push back when:
- the suggestion breaks existing functionality
- the reviewer lacks key context
- the feedback violates YAGNI
- the suggestion is technically incorrect
- the suggestion conflicts with established architecture

Push back with:
- specific technical reasoning
- references to code or tests
- a concrete alternative when possible

## Acknowledging Correct Feedback

Prefer:
- `Fixed. [brief description]`
- `Verified and corrected in [location]`
- a direct code change plus verification result

Avoid:
- exaggerated agreement
- long apologies
- unnecessary gratitude

## Examples

**Performative agreement (bad):**

```text
Reviewer: "Remove the legacy code path."
Bad: "You're absolutely right! I'll remove it now."
```

**Technical verification (better):**

```text
Reviewer: "Remove the legacy code path."
Better: "Checking whether that path is still required for older supported targets. If not, I'll remove it; if yes, I'll narrow the fix to the incorrect branch."
```

**YAGNI check (good):**

```text
Reviewer: "Implement proper metrics tracking with storage, filters, and export."
Better: "Checking for real usage first. If nothing calls this path, I'd rather remove it than expand it. If there is active usage, I'll scope the improvement to the current requirements."
```

**Unclear multi-item feedback (good):**

```text
Requester: "Fix items 1-6."
You understand 1, 2, 3, and 6, but 4 and 5 are unclear.
Better: "I understand 1, 2, 3, and 6. I need clarification on 4 and 5 before I implement any of them."
```

**Reasoned pushback (good):**

```text
Reviewer: "Replace this compatibility layer with the newer API."
Better: "That would drop support for our current minimum platform target. I can either keep the compatibility layer and fix the bug in place, or we can explicitly raise the minimum target."
```

**Correcting your pushback (good):**

```text
Reviewer: "This branch is dead code."
You checked and discovered the reviewer was right.
Better: "Verified. This branch is unreachable in the current flow. Removing it now and re-running the relevant tests."
```

## Bottom Line

External feedback is input to evaluate, not an order to obey blindly.

Verify. Question. Then implement.
