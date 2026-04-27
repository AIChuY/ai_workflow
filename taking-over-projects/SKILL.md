---
name: taking-over-projects
description: Use when taking over an unfamiliar software repository and needing orientation before making changes, especially to understand the codebase, map startup or API paths, identify key modules and risks, or prepare maintainer onboarding notes
---

# Taking Over Projects

## Overview

Build an evidence-driven onboarding document that helps a human maintainer start work safely in an unfamiliar software repository. Produce durable Markdown, not just a conversational summary. Prefer code and safe verification over stale docs, and separate verified facts, documented-but-not-rerun claims, inferences, blockers, and maintainer questions.

Follow the repository's existing documentation language when it is clear. If the repo does not make that obvious, follow the current user language.

**Announce at start:** "I'm using the taking-over-projects skill to map this repository and write maintainer onboarding notes before we make changes."

<HARD-GATE>
Do not make implementation changes as part of the onboarding pass unless the user explicitly changes scope. This skill ends with understanding artifacts, not code changes, implementation planning, or architecture redesign.
</HARD-GATE>

## Default Outcome

Finish with:

1. one main onboarding document created or updated in the repository
2. a short conversational summary of scope, findings, blockers, and unknowns
3. explicit follow-up questions only after the first pass when key gaps remain

Prefer one stable document by default. Ask before creating extra docs unless the single document would become misleading or too dense. Keep the main document as the current best known state, not as a session-by-session change log.

## When to Stop and Ask Early

Run a high-signal first pass before asking questions. Ask the user only after that pass if one of these remains true:

- the project purpose is still unclear
- the repo is a monorepo with multiple equally plausible focus areas
- validation needs secrets, services, permissions, or environment facts the repo does not provide
- historical or business context is required to explain why the system exists

## Scope and Document Placement

First decide whether the repo already has a same-responsibility document:

- If a maintainer overview, onboarding guide, or project overview already exists, update that doc conservatively instead of creating a duplicate.
- Treat existing onboarding docs as hypothesis maps, not final truth.
- Preserve human-written content by default and mark sections that were not revalidated this pass.

If no clear same-responsibility doc exists, use these defaults:

- single-project repo: `docs/onboarding/project-overview.md`
- monorepo overview: `docs/onboarding/repo-overview.md`
- focused subsystem inside a monorepo: `docs/onboarding/<subsystem-slug>-overview.md`

For monorepos or very large repos:

1. produce a thin repo-level overview first
2. deepen one subsystem only if the repo provides a clear default focus
3. if no clear focus exists, stop after the repo overview and ask which subsystem to inspect next

## Core Rules

### Prefer evidence over narration

Prefer this evidence order when sources disagree:

1. code
2. safe executable verification
3. repo documentation and comments

Record important conflicts instead of silently choosing a winner.

### Separate fact types explicitly

Use these status terms where certainty matters most:

- `Verified` - checked directly in this pass
- `Documented` - present in repo docs or scripts but not re-run in this pass
- `Inferred` - inferred from code or structure
- `Blocked` - could not be checked safely in this environment
- `Needs More Inspection` - likely answerable with more repo work
- `Questions for Maintainer` - needs human confirmation

Use status terms sparingly. They matter most in quick start, runtime or invocation notes, testing, and open questions.

### Keep the first pass bounded

The goal is a safe working understanding, not repository exhaustion. Prioritize:

- why the project exists
- how it starts, runs, or is invoked
- the main request, job, or API paths
- the core modules and boundaries
- the shortest useful verification path
- the major hotspots, risks, and documentation drift

Do not build a full call graph or rewrite adjacent architecture docs by default.

## Workflow

Follow this sequence:

1. scan the repo using `references/repo-scan-checklist.md`
2. read any same-responsibility onboarding doc as a hypothesis map
3. determine scope: single-project, monorepo overview, or focused subsystem
4. trace the main runtime model
5. inspect core modules, code organization, configuration, and tests
6. run lightweight safe verification where a clear non-destructive path exists
7. create or update the main onboarding document using `references/onboarding-template.md`
8. self-review with `references/onboarding-review-checklist.md`
9. return a short summary plus unresolved questions

## Main Runtime Model

Identify the main path before diving into secondary details:

- long-running app or service: startup path, request or job flow, main handlers
- CLI or tool: invocation entrypoint, command routing, main actions
- library or SDK: public API surface, primary integration path, key extension points

Prefer one to three key paths. That is enough for a first pass.

## Verification Policy

Default to light, safe, non-destructive verification:

- help commands
- read-only inspection
- lint, type-check, or static checks
- short targeted tests
- short local startup or invocation checks when safe

Avoid by default:

- migrations or seeds
- deploys or releases
- commands that write to shared or external state
- tests that obviously touch production-like systems without confirmation

If verification is blocked, keep writing the document and record the limitation explicitly. Only mark something `Verified` for the environment and code state actually checked in this pass.

## Main Document Requirements

Keep the main onboarding document summary-first and human-readable:

- use stable relative paths and filenames instead of line numbers
- keep sections even when they are brief
- use "Not yet verified," "Not applicable," or "Needs more inspection" instead of silently dropping a section
- use Mermaid only when a small diagram is materially clearer than text
- place `Human Notes / Team Notes` at the end and do not rewrite that section by default

The document should cover:

1. `Start Here / Quick Start`
2. `Freshness and Scope`
3. `Current Focus` when the user has a task in mind
4. `Project Snapshot`
5. `Purpose and Functionality`
6. `System Workflow`
7. `Core Modules and Boundaries`
8. `Code Organization and Conventions`
9. `Runtime, Invocation, and Operations`
10. `External Integrations and Data Boundaries`
11. `Testing and Verification`
12. `Hotspots and Risks`
13. `Suggested Reading Order`
14. `Change Map`
15. `Unknowns and Next Questions`
16. `Domain Terms and Acronyms` when useful
17. `Human Notes / Team Notes` when present

Use `references/onboarding-template.md` for the section skeleton and phrasing cues.

## Evidence Notes

Add short `Evidence:` notes for conclusions that materially affect:

- project purpose and scope
- runtime or invocation behavior
- commands the maintainer should run
- hotspots and risks
- contradictions with existing docs

Do not turn the document into an audit spreadsheet. Evidence should make important claims traceable, not overwhelm the page.

## Red Flags

Stop and correct course if you catch any of these:

- writing a polished summary without code-backed evidence
- treating old docs as truth without checking the code
- expanding the scan indefinitely instead of bounding the first pass
- drifting into implementation planning or solution design
- rewriting adjacent docs that have different responsibilities
- creating multiple onboarding docs before the main document is solid
- hiding uncertainty instead of recording `Blocked`, `Needs More Inspection`, or `Questions for Maintainer`

## Completion Criteria

Stop when the maintainer can safely start work. The onboarding pass is complete when the main document gives:

- clear scope for this pass
- project purpose and major responsibilities
- one to three key paths
- core module boundaries
- code organization and style cues
- useful run or verification commands, or an honest explanation of why they could not be checked
- major hotspots, risks, and unknowns
- a practical reading order and change-entry map

## Hand-Offs

This skill ends with understanding artifacts. For next steps:

- use `brainstorming` when the user has a rough change idea that still needs a design
- use `writing-plans` when the user wants a change plan
- use `systematic-debugging` when the user has a concrete bug
- use `requesting-code-review` after work is complete
