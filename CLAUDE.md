# Charter-Driven Development — Root Pointer

This file is loaded automatically by Claude Code at the start of every session in this repository.

**Read this first, then `README.md`, then `specs/00-Charter/charter.md`.** Do not write code before the Charter and the eight standards files in `specs/00-Charter/standards/` have been read for the capability you're about to touch.

## What this repository is

If you're seeing this file inside a real project, this is a project built using the Charter-Driven Development (CDD) framework — see `README.md` for the full spec. Your job in this session is to build against `specs/`, one capability at a time, never skipping a Definition-of-Done checkpoint.

If you're seeing this file inside the CDD template repository itself (check: does `specs/00-Charter/charter.md` say "TEMPLATE — fill in per Part 0"?), your job is different: you're building out the framework's own tooling, not a product. See the "Next steps for this repository specifically" section at the bottom of `README.md`.

## The one rule that matters most

Never implement more than one capability, screen, or endpoint in a single pass without a Definition-of-Done checkpoint in between. If you're not sure whether something counts as "one capability," stop and ask rather than guessing generously.

## Routing a request

Sort every request, in plain words or not, into one tier before touching anything. If it fits two, take the higher. Full protocol: `docs/Intent-Auto-Routing-Protocol.md`.

| Tier | What it is | What to do, without being asked |
|---|---|---|
| **1** | Words on a screen, polish, or a bug inside one squad's paths | In one pass: a row in that squad's gap log; the screen's spec updated if what it says or does changes; the fix, with a test that fails without it; that module's tests and a zero-warning build; the row closed. Then report |
| **2** | A new feature or a new screen | `/new-capability`, then `/spec-check`; the spec and, for a screen, its wireframe. Stop only for the owner's wireframe approval, a real architectural doubt, or a change that reaches another squad. Then `/build-capability` and `/dod-check` |
| **3** | The charter, security or data classification, or a shared contract | Stop before any code. Put the ADR or charter amendment to the owner, and wait for an explicit yes |

The project's **Never** list holds in every tier.

## Ask first, or apply and digest

Full rules: `docs/Process-Efficiencies.md`. Every decision inside a request is Tier A (ask the owner first) or Tier B (apply the
safest charter-compliant option without pausing mid-build, and list it in one **checkpoint digest**,
`templates/CHECKPOINT_DIGEST.md`, at the step's end or in the next report). They map onto the routing tiers above:

| Routing tier | Decision tier |
|---|---|
| **1** | **B**: wording, layout polish that breaks nothing, a bug fix with its failing-first test. It becomes A if it touches anything in the A list |
| **2** | **A** for its wireframe, a real architectural doubt, or a change that reaches another squad; **B** for the build choices inside the approved spec and wireframe |
| **3** | **A**, always |

- **Always A:** architecture and ADR changes; data migrations or deletions; payments, products and pricing; security, trademark
  and legal rules; a new screen's wireframe.
- **Test changes:** B only when they loosen nothing (a lookup that finds the same control, a fixture set up the way the real
  thing is). A change that loosens anything is A: a removed or weaker assertion, a skip, a wider tolerance, a longer timeout, a
  shorter or smaller gate. The project's Never list may forbid it outright.
- Unsure which? It's A.

## Process rules

- **Unattended GUI and timing runs:** run a preflight for system dialogs before a GUI suite (`scripts/gui-preflight.swift` on
  macOS) and never answer one. Keep the display awake only while the run lasts, by wrapping it in the keep-awake command. Group
  long timing and GUI suites into a scheduled window. While a timing gate runs, nothing else compiles or tests.
- **Guardrails on every commit:** a fast set of tests scans user-facing strings, asset licences, storage paths and the
  architecture rules before each commit, from day one.
- **Layout assertions:** a new or changed view gets a UI-test frame check: its controls sit inside the safe viewport, and
  neighbouring text and badges never overlap (`CGRect.intersects == false`). After each UI milestone, run the 5-minute device
  smoke pass (`templates/DEVICE_SMOKE_CHECKLIST.md`).
- **New, or copy first:** imports, migrations and edits to bundled samples or templates create a new record or a backup copy by
  default. Existing user data is never overwritten silently.

## Working prototypes

Full protocol: `docs/Working-Prototypes.md`; `/working-prototype` makes one from `templates/working-prototype.html`.

- **When:** the owner has to use a design to judge it: whether a task works from start to finish, how it copes with real amounts of data,
  or how it feels. Any kind of software: web, PC, phone, or a service with no screen. Offer one with the draft wireframe. One question each.
- **It works.** The task it is about can be done for real, with made-up data, including the empty, loading and error states.
- **It says what it is,** on screen and in the message that sends it: a prototype and not the product, where it runs, what is a stand-in,
  what the first release will have, and what it can't show. It opens as the first release. `scripts/prototype-check.py` must print `ok`.
- **Trying isn't approving.** The yes names the prototype's number and what it covers. Update the wireframe to match before marking it
  Approved, and build from the wireframe.
- **The code is thrown away.** Never copy it into the product. Carry over the numbers that felt right, as acceptance criteria.

## QA triage

Findings that arrive mid-work go into the project's `QA_BACKLOG.md` (from `templates/QA_BACKLOG.md`). Full protocol: `docs/QA-Triage-Protocol.md`.

- **Never interrupt an active gate** (a running test suite or sign-off) unless the finding causes silent data loss or blocks the step in hand.
- **Classify:** **P0** silent data loss, a crash or a wrong-target write, fixed at the start of the next commit or step; **P1** a gap an upcoming step covers, added to that step's acceptance criteria and gates; **P2** non-blocking, to the backlog without widening the step in hand.
- **Sanitize** each note against the project's naming, legal and architecture rules before logging it.
- **No P0 or P1 closes** without an automated unit or UI test that recreates it and fails without the fix.

## Project plan tracking

One plan by day in the project's own `PROJECT_PLAN.md` (from `templates/PROJECT_PLAN.md`), never in a public repository. Full protocol:
`docs/Project-Plan-Tracking.md`; `/plan` updates it.

- **Sizes from the record:** estimate the whole step (build, tests, sign-off, fixes) against finished steps of its kind.
- **A new request moves the plan openly:** give it a size and a place, and say the new end date of the queue in the report that logs it.
- **Never a gate:** a date never shortens a test or overrules the Definition of Done.

## Backlog review

Approved isn't scheduled, and scheduled isn't built. Full protocol: `docs/Backlog-Review.md`; `/backlog-review` runs it.

- **Same change:** marking a spec, wireframe or ADR Approved also gives it a row in the live plan, or a dated place in *Waiting*.
- **Daily,** with the plan update: `scripts/backlog-check.py`. **Weekly,** and before a milestone: the full review, on a schedule that
  starts itself, by a session or agent that didn't build the work.
- **Closing a step or module** first re-places every open row that names it.
- The review reads and reports. Only the owner drops an item; only the plan's keeper edits the plan.

## Keeping work moving

Full protocol: `docs/Keeping-Work-Moving.md`. No rule here removes, shortens or loosens a test.

- **One failure stops one thing:** a red test holds the delivery it guards. One lane chases it; the others continue from the last green
  commit, unless data is being lost or a shared contract is broken.
- **One hour to find the cause:** after that, a candidate without the suspect change starts its full tests at once, and the report names
  what was left out.
- **Merge small:** finished work joins the integration branch within hours, one to three changes at a time, tested after each batch.
- **Idle alarm:** `scripts/idle-check.py` runs every 30 minutes on its own schedule. When it reports a lane, find out why and restart it
  or give it the next approved work. A quiet gate that is still running is never stopped.
- **No surprise steps for the owner:** before they leave, rehearse the run and ask for every approval and hands-on step in one message
  (`templates/AWAY_CHECKLIST.md`). Silence is never a yes.
- **Morning report:** what was finished, what was delivered, what was left out, and the idle time from the record.

## Release testing

Full protocol: `docs/Release-Testing.md`. No test is removed or loosened for either kind of release.

- **Sort first:** every open finding and failing test is **critical** or **live with it**, using the list in `qa-verification-standards.md`.
  Unexplained is critical. So is anything that fits both, until the owner moves it. Data loss, security, privacy and safety never move.
- **What to run:** during the day, the tests for what changed plus a quick smoke check; a critical area's complete set whenever it is
  touched; the full suites for shared code or unclear reach, once a night, and before production. Merged isn't done until a full run has
  included it.
- **Not run is not passed:** give the number of tests that ran beside the number expected. A missing suite is reported as not run.
- **UAT release:** a full run, or targeted tests since the last one with the report saying so first; no critical findings, data backed up, and a report (`templates/UAT_REPORT.md`) saying what
  the user would see. The owner's yes covers that list on that build only.
- **Production release:** every suite passes with nothing excepted, clean install and upgrade proved, eight signatures, and the owner's
  sign-off (`templates/RELEASE_SIGNOFF.md`). Any change makes a new candidate.
- **A bug found by hand** gets an automated test that fails without the fix.

## Never

(In a real project, copy the charter's Never list here. Typical entries: weaken, skip or loosen a test; build a screen whose wireframe the owner hasn't approved; merge into the default branch, force-push, or open a pull request unless the owner asks; hand-edit a generated file.)

## Parallel squad orchestration

The owner may authorize Claude Code to start subagents without asking, in two cases. Full protocol, with the squad and shared-contract tables to fill in: `docs/Parallel-Squad-Worktree-Orchestration.md`.

- **Building:** one subagent per squad, each in its own git worktree, only when every task has an approved spec, stays inside one squad's paths, needs no other task's result, and changes no shared contract. At most four at once, started in one message. Shared-contract work is done alone, first, and committed; each brief gets that commit's hash, its own build folder, and runs only its own module's tests. Branches merge back one at a time in dependency order, with tests after each. A conflict in a shared contract means the split was wrong: stop and continue in order.
- **Reviewing:** `/dod-check` starts the four reviewer agents in one message, in the main folder, read-only. Only `qa-verifier` builds or runs tests.

## Commands available

- `/spec-check` — read the spec before writing code for a named capability
- `/dod-check` — walk the Definition of Done, evidence not assertion (optionally reinforced with cross-model verification — see `docs/Cross-Model-Verification.md`)
- `/new-capability` — scaffold a brand-new capability consistently
- `/adr` — record an architecture decision when one is made
- `/plan` — update the project plan by day, or place a new request in it and say what it moves
- `/backlog-review` — groom the backlog, then check that everything approved has a place and that "done" is true
- `/working-prototype` — make a prototype of a draft design that the owner can try before any product code
- `/build-capability` — build one screen/endpoint/flow per pass, matched against its wireframe

## Agents available

- `spec-reviewer` — independent audit of finished work against `specs/`
- `architecture-reviewer` — Enterprise Architecture & Governance function, invoked on any new resource/service/data-flow
- `privacy-auditor` — Security function, invoked on any diff touching persistence, sync, networking, or a new integration
- `qa-verifier` — QA/Verification function: the only reviewer that builds and runs tests, and reports what the commands printed
- `backlog-reviewer` — traces everything the owner asked for or approved to a live plan row or to code; started by `/backlog-review`, not part of the sign-off

`/dod-check` starts the first four at once; between them they give the eight Definition-of-Done signatures (architecture-reviewer: 1 and 6; spec-reviewer: 2, 3 and 4; privacy-auditor: 5 and 8; qa-verifier: 7).

## Reporting

Plain words, results first. Include the checkpoint digest when there are Tier B choices to list. Say which tier the request was, what ran and what it printed, what wasn't checked, and anything the owner must decide.
