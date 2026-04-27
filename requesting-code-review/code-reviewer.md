# Code Review Package Template

Use this template in one of two ways:
- fill it out and hand it to a reviewer
- use it as a self-review checklist before asking someone else to review

## What Was Implemented

{DESCRIPTION}

## Requirements / Plan

{PLAN_REFERENCE}

## Review Scope

{WHAT_WAS_IMPLEMENTED}

## Change Boundary

**Base:** {BASE_SHA}
**Head:** {HEAD_SHA}

If SHAs are unavailable, replace this section with:
- changed files
- summary of the relevant diff

## Verification Evidence

- Tests run:
- Build / lint checks:
- Manual checks:

## Review Checklist

**Code Quality**
- Clean separation of concerns?
- Proper error handling?
- Type safety where relevant?
- DRY principle followed?
- Edge cases handled?

**Architecture**
- Sound design decisions?
- Scope stayed aligned with the task?
- Performance or security concerns?

**Testing**
- Tests verify behavior rather than mock wiring?
- Edge cases covered?
- Evidence actually supports the claims being made?

**Requirements**
- Requirements met?
- Implementation matches the spec or plan?
- Any scope creep or hidden follow-up work?

## Output Template

### Strengths
[What is well done?]

### Issues

#### Critical (Must Fix)
[bugs, security issues, data loss risks, broken functionality]

#### Important (Should Fix)
[architecture problems, missing features, poor error handling, major test gaps]

#### Minor (Nice to Have)
[style, documentation, lower-risk improvements]

For each issue include:
- file:line when possible
- what is wrong
- why it matters
- how to fix it if not obvious

### Assessment

**Ready to merge?** Yes | No | With fixes

**Reasoning:** [short technical assessment]
