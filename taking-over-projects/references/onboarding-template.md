# Onboarding Document Template

Use this as the default skeleton for the main onboarding artifact. Keep the final document concise and readable. Remove any guidance comments before saving the finished document.

```markdown
# Project Overview

## Start Here / Quick Start

- First files or docs to open:
- Shortest useful verification command:
- Main entrypoint or reading path:
- Immediate blockers or limits:

## Freshness and Scope

- Last reviewed:
- Reviewed against branch and commit:
- Working tree state:
- Reviewed on / validated in:
- Covered in this pass:
- Not covered in this pass:

## Current Focus

- Most relevant modules for the current task:
- Most relevant commands:
- Task-specific risk areas:

## Project Snapshot

Short paragraph covering purpose, primary users or operators, and current status when discoverable.

## Purpose and Functionality

- Problem the project solves:
- Major features or responsibilities:
- What it does not appear to do:

## System Workflow

- Top-level operating model:
- Key path 1:
- Key path 2:
- Key path 3:

## Core Modules and Boundaries

- `path/to/module` - responsibility
- `path/to/module` - responsibility
- Important dependencies between them:

## Code Organization and Conventions

### Repository Map

- `path/` - what lives here
- `path/` - what lives here

### Conventions That Affect Changes

- Naming, layering, ownership, adapters, plugin boundaries, or generation rules:
- Areas that are generated, vendored, or not the best first reading targets:

## Runtime, Invocation, and Operations

- Recommended local startup or invocation path:
- Build or install steps:
- Runtime dependencies:
- Configuration model:
- Environment variables, services, or secrets references:
- Build, publish, or deploy flow when clearly evidenced:

## External Integrations and Data Boundaries

- Databases:
- Queues:
- Third-party APIs:
- Internal services:
- Important persisted state:

## Testing and Verification

- How tests are organized:
- Shortest useful local verification commands:
- Commands actually run this pass:
- Validation gaps or blockers:

## Hotspots and Risks

- Complex code paths:
- Critical abstractions:
- Failure-prone areas:
- Documentation drift:
- Missing reliable validation:

## Suggested Reading Order

1. First files or docs to read
2. Second-pass areas for deeper study
3. Optional deep-dive paths

## Change Map

- For runtime behavior changes, start in:
- For configuration changes, start in:
- For API or interface changes, start in:
- For tests, start in:

## Unknowns and Next Questions

### Needs More Inspection

- Item:

### Questions for Maintainer

- Item:

## Domain Terms and Acronyms

- TERM - meaning

## Human Notes / Team Notes

Preserve this section for human-maintained context. Do not rewrite it by default.
```

## Status and Evidence Usage

Use status terms only where certainty matters:

- `Verified`
- `Documented`
- `Inferred`
- `Blocked`
- `Needs More Inspection`
- `Questions for Maintainer`

Good pattern:

```markdown
- Shortest useful verification command: `npm test -- --runInBand`
  Status: `Documented`
  Evidence: `package.json`, `.github/workflows/ci.yml`
```

Use `Evidence:` notes for claims that materially affect project purpose, runtime behavior, validation guidance, or risk calls.
