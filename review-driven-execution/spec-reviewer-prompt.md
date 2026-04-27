# Specification Compliance Checklist

Use this checklist after implementation and before code quality review.

## Inputs

- **Packet ID:** [packet ID]
- **Requested packet:** [full packet text]
- **Implementation summary:** [what was built]
- **Files to inspect:** [list of changed files]

## Rules

Do not trust the implementation summary on its own.

Verify by reading the actual code and tests:
- compare the change to the packet line by line
- stay inside the packet boundary
- look for missing requirements
- look for extra features or scope creep
- look for misunderstandings of the task

## Checklist

**Missing requirements**
- Was every requested behavior implemented?
- Was any acceptance criterion skipped?
- Are there claims in the report that the code does not support?

**Extra work**
- Were unrequested features added?
- Was the solution over-engineered?
- Did the change quietly expand the task boundary?

**Misinterpretation**
- Did the implementation solve the right problem?
- Did it follow the intended constraints?
- Did test coverage line up with the requested behavior?

## Output

Write the result in a form that can be copied into the packet file's `Review Record`.

- **Assessment:** Spec compliant | Issues found
- **Findings:** [file:line references where possible, plus what is missing, extra, or misunderstood]
- **Required fixes before completion:** [specific list, or `none`]

If `Assessment` is `Issues found`, quality review must not begin yet.
