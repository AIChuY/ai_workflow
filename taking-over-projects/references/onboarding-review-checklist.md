# Onboarding Review Checklist

Use this checklist after drafting or updating the onboarding document.

## Scope and Placement

- Did I update an existing same-responsibility onboarding doc instead of creating a duplicate when one already existed?
- If I created a new doc, is the path consistent with repo conventions or the default onboarding paths?
- For a monorepo, did I keep the first pass bounded and make the scope explicit?
- If the repo has multiple plausible focus areas, did I stop after the thin overview and ask what to deepen next?

## Evidence and Honesty

- Are purpose, runtime, validation, and risk claims backed by code, safe command output, or clearly labeled repo docs?
- Did I record conflicts between code and docs instead of silently flattening them?
- Did I distinguish `Verified`, `Documented`, `Inferred`, `Blocked`, `Needs More Inspection`, and `Questions for Maintainer` where they matter?
- Did I avoid implying that something was re-run when it was only read from docs or scripts?
- Did I avoid guessing tool versions, runtime expectations, or business purpose when the repo did not support the claim?

## Main Document Coverage

- Does the document include `Start Here / Quick Start`?
- Does it include `Freshness and Scope` with branch or commit and working-tree state when git data exists?
- Does it explain project purpose and major responsibilities?
- Does it describe one to three key paths instead of an exhaustive call graph?
- Does it map core modules and major boundaries?
- Does it explain code organization and conventions that affect safe edits?
- Does it cover runtime or invocation, configuration, integrations, tests, and risks?
- Does it include a practical reading order and change-entry map?
- Does it keep unresolved items under `Needs More Inspection` and `Questions for Maintainer`?

## Quality Bar

- Is the document readable as maintainer documentation rather than as an agent prompt?
- Is the document concise enough to scan quickly?
- Did I avoid line-number citations and prefer stable relative paths?
- Did I avoid over-linking every claim?
- Did I keep adjacent docs with different responsibilities intact and summarize or link instead of rewriting them?
- If `Human Notes / Team Notes` exists, did I preserve it and leave it at the end?

## Boundary Control

- Did I stop short of implementation planning unless the user explicitly asked for it?
- Did I avoid making code changes as part of the onboarding pass?
- Did I stop expanding the scan once the maintainer could safely start work?

## Completion Check

The onboarding pass is good enough to stop when the document now gives:

- clear scope for this pass
- project purpose and major responsibilities
- one to three key paths
- core module boundaries
- useful run or verification guidance, or an explicit statement of why it is blocked
- major hotspots, risks, and unknowns
- a practical reading order and change-entry path
