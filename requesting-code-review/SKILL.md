---
name: requesting-code-review
description: Use when completing tasks, implementing major features, or before merging to prepare a review package that verifies the work meets requirements
---

# Requesting Code Review

Prepare a review package that gives another reviewer enough context to check the work properly.

**Core principle:** make review easy to perform well. Do not ask for review with vague scope or missing evidence.

## When to Request Review

Strongly consider review:
- after a major task or milestone
- before merge
- after risky refactors
- when you want an outside check on requirements or code quality

## How to Prepare the Review Package

1. Define the review scope
   - what changed
   - what requirements it should satisfy
   - what the reviewer should focus on

2. Capture the change boundary
   - use git SHAs if available
   - if not, provide changed files and a summary of the diff

3. Attach verification evidence
   - tests run
   - build or lint results
   - manual checks that matter

4. Fill out `code-reviewer.md`
   - use it as a checklist for yourself
   - or hand it to a human reviewer or user-managed agent

## Request the Review Explicitly

Once the package is ready, stop and ask who should perform the review:

> "Review package ready. Do you want me to:
>
> 1. review it in this session
> 2. hand it to another person
> 3. prepare it for a user-managed agent
>
> Which review path do you want?"

Do not assume delegation or outside review.

## Review Response Handling

- Fix Critical issues before proceeding
- Fix Important issues before calling the work done
- Record Minor issues for later if they do not block correctness
- Push back when feedback is technically wrong, but do so with evidence

## Red Flags

**Never:**
- ask for review without explaining the scope
- ask for review without verification evidence
- proceed with known important issues because "review already happened"
- assume the reviewer will infer missing context from the diff alone
