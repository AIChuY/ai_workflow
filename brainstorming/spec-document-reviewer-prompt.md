# Design Review Checklist

Use this after writing a design note or spec. You can run through it yourself or hand it to another person as a review checklist.

## What to Check

| Category | What to Look For |
|----------|------------------|
| Completeness | TODOs, placeholders, "TBD", missing sections |
| Consistency | Internal contradictions, conflicting requirements |
| Clarity | Requirements ambiguous enough to build the wrong thing |
| Scope | Too broad for one implementation effort |
| YAGNI | Unrequested features, over-engineering |

## Calibration

Only flag issues that would create real planning or implementation mistakes.

Examples of real issues:
- a missing requirement that changes behavior
- contradictory requirements
- scope that actually describes multiple projects
- ambiguous statements that could lead to two different implementations

Examples of non-blocking feedback:
- stylistic wording preferences
- minor phrasing improvements
- a section being shorter than another section

## Output Template

```markdown
## Design Review

**Status:** Approved | Issues Found

**Issues (if any):**
- [Section]: [specific issue] - [why it matters]

**Recommendations (advisory):**
- [suggestions for improvement]
```
