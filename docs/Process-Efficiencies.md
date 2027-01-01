# Process Efficiencies (CDD v2)

Five rules that keep a charter-driven build moving without losing control of it. Each one came from a delay or a near miss
that happened more than once: a build paused for a one-word approval, a night of UI tests failed by a system dialog, a naming
rule that slipped back in, a label that overlapped on a real screen, user data overwritten by an import. Copy them into the
project's `CLAUDE.md` and runbook, adapted to its own tools.

## 1. Decision tiering: ask first, or apply and digest

| Tier | What | What happens |
|---|---|---|
| **A: always ask the owner first** | Architecture and ADR changes; data migrations or deletions; payments, products and pricing; security, trademark and legal rules; a new screen's wireframe; any test change that loosens anything | Stop before the change. Put the decision to the owner and wait for an explicit yes |
| **B: apply, then digest** | Low-risk wording, layout polish that breaks nothing, and test-harness changes that loosen nothing | Take the safest option the charter allows, without pausing mid-build, and list it in the **checkpoint digest** |

They map onto [intent auto-routing](Intent-Auto-Routing-Protocol.md)'s tiers:

| Routing tier | Decision tier |
|---|---|
| **1** | **B**: wording, layout polish that breaks nothing, a bug fix with its failing-first test. It becomes A if it touches anything in the A list |
| **2** | **A** for its wireframe, a real architectural doubt, or a change that reaches another squad; **B** for the build choices inside the approved spec and wireframe |
| **3** | **A**, always |

- **Test changes:** B only when they loosen nothing (a lookup that finds the same control, a fixture set up the way the real
  thing is). A change that loosens anything is A: a removed or weaker assertion, a skip, a wider tolerance, a longer timeout, a
  shorter or smaller gate. The project's Never list may forbid it outright.
- **Checkpoint digest:** one list, at the end of the step or in the next report, of every Tier B choice made since the last one:
  what changed, where, and why that option. The owner can reverse any item in a single reply. Template:
  [`templates/CHECKPOINT_DIGEST.md`](../templates/CHECKPOINT_DIGEST.md).
- **Unsure which tier?** It's Tier A.

## 2. Unattended GUI and timing runs

- **Preflight before any GUI suite.** Check the screen for operating-system notifications, permission prompts and crash dialogs
  that would cover the app under test. On macOS, [`scripts/gui-preflight.swift`](../scripts/gui-preflight.swift) lists them,
  and needs no screen-recording permission. If one is up, the person at the machine closes it. The test run never answers a
  system dialog.
- **Keep the display awake only while the run lasts.** Wrap the run in the keep-awake command, for example
  `caffeinate -dimsu <command>` on macOS. Normal sleep then comes back the moment it ends. Never leave a keep-awake process
  running on its own.
- **Group long suites into a scheduled window.** Timing gates, full UI suites and clean builds run together, overnight or
  whenever the machine is otherwise idle. Fast tests still run on every change.
- **Nothing else runs during a timing gate.** No compiling or testing in another checkout or worktree: competing load makes
  timing tests fail for reasons that have nothing to do with the code.
- **Rehearse what runs while the owner is away,** and ask for every approval it could need before they leave:
  [Keeping Work Moving](Keeping-Work-Moving.md) §5.

## 3. Guardrail tests on every commit, from day one

- From the first commit, a small, fast set of unit tests scans the source:
  - user-facing strings for forbidden names and marks;
  - bundled assets for a recorded licence;
  - storage paths, so files are written only where the charter says;
  - the architecture rules (forbidden imports, threading and real-time constraints, module boundaries).
- Run that set before every commit (one script, or a pre-commit hook). The full suite runs on the schedule
  in [Release Testing](Release-Testing.md) §7.
- When the charter gains a rule that a scan can check, the scan is added in the same change, so the rule can't drift.

## 4. Layout assertions and a real-device smoke pass

- **Every new or changed view gets a frame check in its UI test.** Its controls sit inside the safe viewport, and neighbouring
  text, badges and bars never overlap (`CGRect.intersects == false`, or the equivalent in the project's UI test tool).
- **After each UI milestone, a 5-minute smoke pass on a real device,** from a short checklist the owner can run without
  instructions. Template: [`templates/DEVICE_SMOKE_CHECKLIST.md`](../templates/DEVICE_SMOKE_CHECKLIST.md). Anything wrong goes
  into the QA backlog with its priority.

## 5. New, or copy first: the non-destructive data default

- File imports, library migrations, and edits to bundled samples or templates create a **new record or a backup copy by default**.
- Existing user data is never overwritten silently. Replacing something is an explicit choice the user makes, with the
  original kept until they confirm.
- A change that would delete or migrate data is Tier A (rule 1). Its acceptance tests prove the original survives.
