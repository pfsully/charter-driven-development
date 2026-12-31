# QA Triage & Pipeline Insertion Protocol

Findings arrive while work is under way: from the owner trying a build, a reviewer, a failing test, a user. This protocol says what
happens to each one, so a finding is neither lost nor allowed to derail the step in progress.

## 1. Never interrupt an active gate

A test suite that is running, or a Definition-of-Done sign-off in progress, finishes first. Stop it only if the finding causes silent
data loss or blocks the step in hand (a crash, a build that can't complete). Everything else is logged and routed.

A failing test holds the delivery it guards, not every line of work: see [Keeping Work Moving](Keeping-Work-Moving.md) §1.

## 2. Classify every finding

| Priority | What it is | Where it goes |
|---|---|---|
| **P0** | Silent data loss, a crash, or a write to the wrong target | Fixed at the start of the next commit or step, ahead of anything else |
| **P1** | A feature or UX gap that an upcoming step already covers | Added to that step's acceptance criteria and gates, so it is built and verified there |
| **P2** | A non-blocking improvement | The backlog, without widening the scope of the step in hand |

Priority says when a finding is fixed. Whether a build can go out with it is a separate question: see
[Release Testing](Release-Testing.md) §2.

When a finding fits two, take the higher. When it is unclear which step covers a P1, ask the owner.

## 3. Sanitize before logging

Raw notes are rewritten against the project's own rules before they enter the backlog:

- **Naming and legal:** apply the project's naming and trademark rules (for example, generic names in place of third-party marks).
- **Conventions:** apply the project's fixed conventions (defaults, labels, units) so the backlog never encodes a violation.
- **Architecture:** check anything that touches a constrained area (real-time code, security boundaries, shared contracts) against the
  charter, and route a finding that would need a charter or contract change to the owner as an ADR instead.

## 4. Regression test lock

No P0 or P1 item closes without an automated unit or UI test that recreates the exact scenario and fails without the fix. Its name
goes in the backlog row. A P2 needs one when it changes behavior.

## 5. The backlog

One file, `QA_BACKLOG.md`, started from [templates/QA_BACKLOG.md](../templates/QA_BACKLOG.md). Each row: ID, priority, summary,
target step, regression test, status. A row closes only with the commit that fixed it and the test that proves it.
