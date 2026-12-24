# Development / Engineering Standards

**TEMPLATE — fill in per README.md Part 4, §6. In this template repository, this file stays a template.**

Rules are numbered `DV-<n>`. Replace every `<placeholder>`.

## Required patterns
(e.g., all state transitions go through one shared function; no
direct writes that bypass it.)

### DV-1 <Pattern name>
Every <operation> goes through `<shared function or layer>` in `src/<area>/`. Nothing calls `<lower layer>` directly. Enforced by `<test or lint rule>`.

### DV-2 Generated files are generated
`<generated file>` is produced by `<generator>` from `<source file>`. Never hand-edit it.

### DV-3 Environment-specific code stays in one place
Code that differs by platform or environment lives only in `src/<area>/platform/` (or the build's equivalent).

## Non-functional requirements
(Performance, scalability, and error-handling expectations that apply
regardless of which capability is being built.)

### DV-4 Limits
| What | Limit | Proved by |
|---|---|---|
| <e.g. response time, memory, startup time> | <limit> | <test name> |

### DV-5 Errors
<How errors are surfaced, retried, logged (within SE-7) and shown to users (within UX-2)>.

### DV-6 Concurrency
<The concurrency model, and what may and may not run on which thread, process or worker>.

## AI-assisted development practices
(How the builder directs Claude, what output must be reviewed
before merge, and what "reviewed" actually means.)

### DV-7 Working with Claude
- One capability per pass (`/build-capability`), then `/dod-check`.
- Requests are routed by tier first (`docs/Intent-Auto-Routing-Protocol.md`).
- Parallel subagents only under `docs/Parallel-Squad-Worktree-Orchestration.md`.
- Whoever wrote the code doesn't sign for it: reviewers start fresh.

### DV-8 Git
Branch from the phase branch, never the default branch. Commit messages follow `<type>(<scope>): <summary>`. Never force-push or merge to the default branch unless the owner asks.

## Standing technology defaults
(The named default stack(s) for new builds of this platform type —
see README.md Part 3.2/3.3. Changing this section is a charter
amendment, not a per-project choice.)

| Layer | Default | Minimum version | Why |
|---|---|---|---|
| <language / framework / store / build tool> | <choice> | <version> | <reason> |

## Owned by
Development/Engineering (or: the founder/lead, wearing this hat).
Reviewed every [cadence]. Signed in the Definition of Done by `architecture-reviewer` (signature 6).
