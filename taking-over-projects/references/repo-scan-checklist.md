# Repo Scan Checklist

Load this reference at the start of a takeover pass. The goal is a bounded first-pass scan that finds the project's purpose, runtime model, core modules, validation path, and major risks without trying to read the entire repo.

## 1. Establish Repo State

- Identify the current branch or ref if git data is available.
- Check whether the working tree is clean or dirty.
- Capture a small amount of recent activity when it helps explain active areas.
- Record the environment you are inspecting in, especially when commands are blocked or partially available.

## 2. Map the Top Level

- List top-level directories and identify obvious product areas, packages, services, apps, or libraries.
- Note `docs`, `scripts`, `tests`, `.github/workflows`, containers, deployment manifests, and generated or vendored directories.
- Decide early whether the repo looks like a single project or a monorepo.

## 3. Read the Highest-Signal Docs

Prioritize:

- `README*`
- `docs/`
- `CONTRIBUTING*`
- `AGENTS.md`
- developer setup docs
- architecture or maintainer overview docs

Treat docs as hypotheses. Confirm important claims against code and feasible command output.

## 4. Find Tooling and Runtime Clues

Inspect manifests and pinned toolchain files such as:

- `package.json`
- `pyproject.toml`
- `requirements*.txt`
- `Cargo.toml`
- `go.mod`
- `Dockerfile`
- `.tool-versions`
- `.nvmrc`
- `.python-version`
- CI workflow files

Look for:

- runtime languages and frameworks
- package or workspace layout
- script entrypoints
- pinned versions
- install, build, and test commands

## 5. Identify the Main Entry Path

Find how the project actually starts or is consumed:

- app or service: server bootstrap, worker startup, scheduler entrypoint
- CLI: root command, subcommand router, main executable
- library or SDK: public exports, documented integration path, key examples

Prefer the primary path over a full traversal.

## 6. Inspect Core Modules and Boundaries

- Identify which directories hold the main handwritten source.
- Separate primary source from generated, vendored, fixture, benchmark, or migration-heavy areas.
- Map major module responsibilities and the most important dependencies between them.
- Note conventions that affect safe changes: layering, naming, adapters, plugin boundaries, codegen, or ownership patterns.

## 7. Inspect Configuration and Data Boundaries

Look for:

- environment variable references
- config files and config loaders
- database, queue, cache, filesystem, and object-store usage
- third-party APIs and internal services
- secrets references without copying secret values

Record presence, purpose, and location. Do not copy sensitive values into the onboarding document.

## 8. Inspect Tests and CI

- Find test directories, harnesses, and naming conventions.
- Inspect CI workflows for the canonical validation path.
- Prefer the shortest useful local verification path instead of a full suite.
- If no reliable validation path exists, treat that as a risk.

## 9. Run Safe Verification

Allowed first-pass checks usually include:

- help commands
- read-only inspection
- lint, type-check, or static analysis
- short targeted tests
- short startup checks that do not touch shared state

Avoid destructive, stateful, or production-like operations unless the user explicitly approves them.

## 10. Decide Whether the First Pass Is Enough

Stop the first pass when you can answer most of these with evidence:

- What is the project for?
- How does it start or get invoked?
- What are the main flows?
- Where does the core logic live?
- What is the shortest useful validation path?
- What are the major hotspots or risks?

If the repo is still too large, create the thin overview, record what remains unclear, and ask the user where to go deeper.
