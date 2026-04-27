# Code Quality Checklist

Use this checklist only after the specification compliance check passes.

## Inputs

- **Packet ID:** [packet ID]
- **Task summary:** [what was implemented]
- **Requirements:** [packet text or spec excerpt]
- **Files changed:** [list]
- **Verification run:** [tests, build, lint, manual checks]

## Checklist

**Structure**
- Does each file have one clear responsibility?
- Are interfaces understandable without reading every internal detail?
- Did the implementation respect the intended file structure from the plan?

**Maintainability**
- Are names clear and consistent?
- Is duplicated logic justified, or should it be refactored now?
- Did the change make an already-large file meaningfully worse?

**Correctness**
- Are error paths and edge cases handled?
- Do tests verify behavior rather than mocks?
- Is the verification evidence sufficient for the claims being made?

**Scope discipline**
- Did the change stay focused on the packet?
- Did it avoid unrequested improvements?
- Is any follow-up work worth surfacing before the next packet?

## Output

Write the result in a form that can be copied into the packet file's `Review Record`.

- **Strengths:** [specific good choices]
- **Issues:** [Critical | Important | Minor]
- **Assessment:** Ready to move on | Fix issues first
