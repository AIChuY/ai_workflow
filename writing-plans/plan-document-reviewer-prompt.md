# Plan Review Checklist

Use this after writing a plan. You can run through it yourself or share it with another reviewer.

## Inputs

- **Plan to review:** [plan path or pasted content]
- **Design or requirements:** [source of truth]

## What to Check

| Category | What to Look For |
|----------|------------------|
| Completeness | TODOs, placeholders, missing tasks, missing verification |
| Alignment | Plan covers the design and does not drift in scope |
| Task decomposition | Tasks are clear, bounded, and actionable |
| Buildability | Another engineer could follow the plan without getting stuck |

## Calibration

Only flag issues that would create real implementation trouble:
- missing requirements
- contradictory steps
- vague tasks
- verification that does not actually prove the claim

Minor wording improvements are optional recommendations, not blockers.

## Output Template

```markdown
## Plan Review

**Status:** Approved | Issues Found

**Issues (if any):**
- [Task / Step]: [specific issue] - [why it matters]

**Recommendations (advisory):**
- [suggestions for improvement]
```
