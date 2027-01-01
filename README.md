# Charter-Driven Development (CDD)

A reusable, spec-driven governance framework for AI-assisted builds with Claude Code — one person or a full simulated team. Extracted from independent, real builds that converged on most of this shape on their own, then contributed different pieces to each other. This document is that synthesis, generalized so the next build starts from it instead of rediscovering it.

This is a personal framework — Charter-Driven Development — not a specific employer's or product's process. Any organization or project may use it; its provenance and continued development belong to its author.

---

## How to read this, by role

| If your main concern is... | Read |
|---|---|
| Kicking off a brand-new system right now | Part 0 — Quick Start |
| Governance, control, risk, audit | Executive Summary + Part 1 |
| Running the build day to day, solo or with others | Part 2 |
| The actual folders, files, and tooling to create | Part 3 |
| Filling in the eight standards files for a new system | Part 4 |
| Why this isn't just "adopt GitHub Spec Kit" | Part 5 |
| Regulatory/compliance alignment and audit posture, for a governance body or CISO sign-off | A separate document — `docs/Regulatory-Assessment.md` — kept out of this file so a build session doesn't have to load it |
| Deciding how much process to adopt right now — a legacy system, a small BRD-driven build, or a full squad-simulated program | Adoption Tiers: Lite and Full (below, before Part 0) |
| How Claude decides what process a plain-language request needs (a copy fix, a new screen, a charter change) | `docs/Intent-Auto-Routing-Protocol.md` |
| Running several squads' builds at once with parallel subagents in git worktrees, and the four reviewers in parallel | `docs/Parallel-Squad-Worktree-Orchestration.md` |
| What happens to a bug or QA note that arrives mid-work, and how it is prioritized without derailing the step in progress | `docs/QA-Triage-Protocol.md`, with `templates/QA_BACKLOG.md` |
| When the work will be done, and what each new request moves, by day | `docs/Project-Plan-Tracking.md`, with `templates/PROJECT_PLAN.md` and `/plan` |
| Whether anything the owner asked for or approved has fallen out of the plan, checked on a schedule | `docs/Backlog-Review.md`, with `scripts/backlog-check.py`, `templates/BACKLOG_REVIEW.md` and `/backlog-review` |
| When to ask the owner and when to apply a safe default and report it in a digest; unattended GUI runs; guardrail tests; layout checks; non-destructive data | `docs/Process-Efficiencies.md`, with `templates/CHECKPOINT_DIGEST.md` and `templates/DEVICE_SMOKE_CHECKLIST.md` |
| Whether a design works when someone uses it, before anyone builds it (web, PC, phone or a service), and how to keep a convincing prototype from being taken for the product | `docs/Working-Prototypes.md`, with `templates/working-prototype.html`, `templates/PROTOTYPE_REVIEW.md`, `scripts/prototype-check.py` and `/working-prototype` |
| How to stop one failure, or one unanswered prompt, from idling a whole build, especially overnight | `docs/Keeping-Work-Moving.md`, with `scripts/idle-check.py`, `templates/lanes.json` and `templates/AWAY_CHECKLIST.md` |
| Whether a build is ready for test users, or for everyone, and which known bugs it may go out with | `docs/Release-Testing.md`, with `templates/UAT_REPORT.md` and `templates/RELEASE_SIGNOFF.md` |

---

## Executive Summary

Write the specification first, precise enough to check — and never let Claude build more than one piece before that piece is verified against it. Everything else here — the folder structure, the ownership model, the tooling, the phase discipline — exists to make that one idea hold under real deadline pressure, on a build with twelve simulated squads or a build with exactly one person wearing twelve hats.

Three guarantees this process is built to hold:

- **Nothing changes unread.** Every standard lives in a file, owned by a named function, version-controlled like code.
- **The audit trail is the commit history**, not a status deck or a wiki page that can quietly drift out of sync.
- **"Done" is an evidence requirement, not a self-report.** The Definition of Done is assembled from one concrete, checkable item contributed by each of eight owning functions — never one function's opinion, and never Claude's own assertion that something "works."

What this is explicitly not: a mandate to replace judgment with AI, or a claim that a solo builder needs to actually be eight people. It's the opposite — a way for one person (or a small handful) to get the discipline of eight independent functions checking each other's work, without needing to actually hire eight people to get it.

---

## Adoption Tiers: Lite and Full

Most teams should not start with the full squad-simulated, phase-sequenced, wireframe-gated, subagent-verified version of this process described in Parts 1 through 4. That version earns its ceremony on a program big enough to need it. A single small system, a legacy modernization, or a first attempt at AI-assisted spec-driven development earns something smaller: the same spine — a Charter, standards files, a spec-check habit, a Definition of Done — with the squad/phase/wireframe/subagent machinery left off until the build actually needs it.

**Lite and Full are not two products.** They're the same eight-function spine at two different amounts of ceremony on top. A build never has to choose one forever, and moving from Lite to Full is a sequence of small, named additions (below), not a rewrite.

| Dimension | Lite | Full (Parts 1–4) |
|---|---|---|
| **Charter** | Non-negotiables only — the short list of absolute rules — in one page | Non-negotiables plus, where applicable, `legal-disclaimers-and-consent.md` and a full data-classification scheme |
| **Standards files** | All eight (plus `ai-model-standards.md` if a trained model is in scope) exist, but each is a few sentences — enough to be real, not enough to be exhaustive | Full skeletons per Part 4, fleshed out in detail |
| **spec-check** | Informal: read the relevant standards file(s) before touching that area of code. No command, no path-scoping | `/spec-check` command, path-scoped per squad, backed by `.claude/instructions/` or equivalent |
| **Definition of Done** | A short checklist — architecture, security, business accuracy, engineering pattern, one piece of evidence — in one shared file | Full `definition-of-done.md`: one concrete, checkable item per signature, every time |
| **Squads** | None — one undivided capability list, one person or team doing all eight hats without formally naming them as separate "hats" | Simulated squads (Part 2), each with its own capability spec and gap log |
| **Phase sequencing** | None, or ad hoc — build in the order that makes obvious sense | MVP-style phases with explicit in-scope/out-of-scope, a Definition of Done, and a demo script per phase |
| **Wireframes** | Optional, lightweight — a short description of a screen is enough | Mandatory spec artifact (Part 4, UX) — a screen isn't built until its wireframe exists |
| **Working prototypes** | Optional: the starter's label and its what's-real list are enough | Offered with the wireframe whenever a design has to be used to be judged, and recorded round by round |
| **Subagents** | None, or just `spec-reviewer` | `spec-reviewer` plus `privacy-auditor`, `architecture-reviewer` and `qa-verifier`, started together by `/dod-check` |
| **Gap log** | One shared list for the whole build | One gap log per simulated squad |

**`ai-model-standards.md` is tier-independent.** Whether a build is Lite or Full, the moment a capability ships a trained or fine-tuned model, that file gets filled in — additive status doesn't depend on which tier the rest of the build is running.

### Two Lite entry points

The user of this process may be starting from nothing, but more often is starting from something that already exists. Two Lite entry points cover the common real cases:

1. **Derived-spec Lite — modernizing an existing legacy system.** There's no plain-language system description to intake, because the system already exists and already encodes its own rules, whether documented or not. Read the legacy system directly — its code, its config, whatever documentation survives — and derive the Charter's non-negotiables and each standards file's content from what the system *actually* enforces today, not from what it should ideally do. This is reverse engineering, not aspiration: if the legacy system silently allows something the new Charter shouldn't, name that as an explicit non-negotiable to fix, not an implicit assumption it's already handled. Once the derived spec exists, `spec-check` and the Lite DoD govern *new* changes going forward — this doesn't require retroactively re-certifying the entire legacy system in one pass before any change can be made.
2. **Requirements-derived Lite — a small build from existing BRDs and data-mapping docs.** There's no legacy system, but there's also no need for Part 0's full ground-up capability-inventory exercise, because the business has already written requirements documents and data-mapping/ETL documentation. Map those directly onto the eight standards files and a simple, flat capability list instead of re-deriving them from a founder interview — a BRD's "business rules" section becomes `business-capability-standards.md`'s domain rigor, a data-mapping doc becomes the seed of `ea-standards.md`'s canonical data models and `security-standards.md`'s data classification, and so on. Skip Part 0's squad-simulation and phase-sequencing steps entirely; a Lite build doesn't need them yet.

Both entry points still produce all eight standards files, a Charter, and a Definition of Done — they just get there by deriving from existing material instead of by intake-and-inventory, and they stay Lite until something below justifies growing.

### When to graduate from Lite to Full

Watch for these, and add the corresponding piece of Full — one piece at a time, each recorded as its own dated decision, the same discipline this process already applies to charter amendments (Part 1):

1. **More than one person or Claude session is touching the codebase concurrently.** Scope-bleed stops being a theoretical risk. Add squad simulation (Part 2) first — even before phases or wireframes.
2. **The capability list has grown past a handful, and the dependencies between them aren't obvious anymore.** Add phase sequencing (Part 2's method) so work is ordered by real dependency instead of by whoever's picking up the next task.
3. **Real screens are being built and UX has become load-bearing.** Make wireframes a hard gate (Part 4, UX) instead of an optional description — this is usually the first piece of Full a Lite build needs.
4. **Personal data, a new third-party integration, or a trained model enters scope.** Add the `privacy-auditor` and `architecture-reviewer` subagents; `ai-model-standards.md` was always tier-independent, but Full's subagent discipline is what actually exercises it.
5. **The system needs to be defensible to a real audit, examiner, or governance review.** A shared Lite gap log and an informal spec-check habit are unlikely to hold up the way per-squad gap logs and a full, evidenced Definition of Done do — see `docs/Regulatory-Assessment.md` for what that bar actually looks like.
6. **The team itself grows past one person wearing every hat.** This is the point Full's whole premise — real, separate, independently-owned functions — starts mattering the way it does for a program with real squads.

Add these one at a time, in whatever order the triggers above actually fire, not all at once because Full "seems more thorough." A Lite build that's holding up fine doesn't need to graduate just because Full exists — some systems should stay Lite indefinitely, and that's a legitimate, permanent operating mode, not a waiting room.

---

## Part 0 — Quick Start: Kicking Off a New System

Everything below assumes a Full build. For a Lite build, use the two entry points above instead of steps 1 and 4–6 below, and skip straight to a minimal Charter, minimal standards files, and the Lite Definition of Done — then return to this sequence, one numbered step at a time, as the graduation triggers above actually fire.

This is the operational sequence: start from a plain-language description of a new system and end with a full, buildable spec — every folder in Part 3 populated, every one of the eight standards files in Part 4 filled in, and a phased build runbook ready to execute. Follow it in order. Don't skip to writing code.

1. **Intake.** Get a description of the system in the founder's own words — what it does, who uses it, what data it touches, any constraint that's already fixed (a platform choice, a compliance requirement, a "must never do X"). Don't fill gaps by inventing plausible-sounding requirements — ask, or flag it as an open question in the Charter's non-negotiables section.
2. **Classify the build.** Web, mobile, or both? Answer from Part 3.3 (web) / 3.4 (mobile) which standing default stack applies, or whether this is the first build of its kind and a new standing default needs to be recorded.
3. **Draft the Charter.** Write `specs/00-Charter/charter.md`'s non-negotiables from what's fixed and non-negotiable in the description — the short list of absolute rules that don't get re-litigated per capability. If the system touches regulated, health, financial, or otherwise sensitive data, also draft `specs/00-Charter/legal-disclaimers-and-consent.md` and a data-classification scheme (see Part 4, Security) before anything else.
4. **Inventory the capabilities.** List every distinct thing the business/product does, or will do, at the level of granularity in Part 4 §3 (Business/Product) — not features, capabilities. This becomes `specs/01-Business-Capabilities/business-capabilities.md`'s outline.
5. **Simulate the squads.** Group the capability inventory into logical squads — by domain, not by headcount. A one-person build still gets this step: each simulated squad is a distinct "hat" the builder wears, with its own capability spec and its own gap log, and the same discipline about not silently reaching into another squad's territory applies to yourself as it would to a second team. See Part 2.
6. **Sequence into phases.** Order the simulated squads' work by real dependency, not by preference, into MVP-style phases — each phase gets its own `MVP-N-<Name>-Build-Guide.md` with an explicit in-scope list, an explicit out-of-scope list, a Definition of Done, and a demo script that proves it. See Part 2's phase-sequencing method.
7. **Write the full spec tree.** For each phase/squad, write `specs/00` through `specs/06` (Part 3.1), plus `specs/07-Feature-Specs/` for anything that cuts across more than one squad. Use Part 4's skeletons for the eight standards files — don't leave any of the eight unfilled, even in skeleton form.
8. **Scaffold the tooling.** Create `CLAUDE.md` and `.claude/{commands,agents}` (Part 3.1). That's the whole tooling layer — no second-tool translation layer to maintain.
9. **Write the Build-Procedure files.** One `specs/Build-Procedure-<Squad>.md` per simulated squad from step 5, in the style of Part 2.
10. **Write the phased build runbook.** `Build-Runbook.md` — Phase 0 (orientation, read the spec, no code) through however many phases the sequencing in step 6 requires, each ending in a Definition-of-Done checkpoint before the next phase starts. This is the file a Claude Code session actually executes against, session after session.
11. **Confirm all eight functions are addressable.** Before Phase 1 starts, confirm `specs/06-Definition-of-Done/definition-of-done.md` has one concrete, checkable item sourced from each of the eight standards files in Part 4 — not seven, not a merged ninth opinion.
12. **Only then start Phase 0.**

If a new capability or a scope change shows up mid-build, don't freehand it — re-enter this sequence at step 4 for just that capability: inventory it, assign it to a squad (existing or new), and propose the spec addition before writing any code against it.

---

## Part 1 — Governance & Control

### The eight functions

"Done" means eight functions have each independently confirmed their concern is satisfied — never fewer, never merged into one person's general impression. The first governs the other seven — a deliberate asymmetry, not a promotion to override their domains (see below).

| # | Function | Owns | Standards file |
|---|---|---|---|
| 1 | Enterprise Architecture & Governance | Canonical data models, integration contracts, non-negotiable architecture rules — governs the other seven; convenes any root-level Charter change | `ea-standards.md` |
| 2 | Strategy & Executive Intent | Business strategy, market position, executive sponsorship — why the business is doing this at all | `strategy-standards.md` |
| 3 | Business/Product | Capability inventory, domain rigor, acceptance framing — what a specific capability has to do | `business-capability-standards.md` |
| 4 | UX | Personas, journeys, accessibility, screen-level resilience — additive once real screens exist | `ux-standards.md` |
| 5 | Security | Identity/access, data classification, audit requirements, compliance/framework mapping | `security-standards.md` |
| 6 | Development/Engineering | Required patterns, non-functional requirements, the standing technology default | `dev-standards.md` |
| 7 | QA/Verification | Acceptance criteria format, required evidence, scrutiny of AI-assisted work specifically | `qa-verification-standards.md` |
| 8 | Infrastructure & Cloud Operations | Deployment, scaling, uptime/reliability, and the cost ceiling a build has to hold itself to | `infra-ops-standards.md` |

**A solo build still gets all eight.** One person holds all eight hats, but each hat gets its own explicit pass and its own line in the Definition of Done — "security signed off" means a real, separate check against `security-standards.md` happened, not that the same mental pass that wrote the code also silently counted as reviewing it. This is the single most important discipline for a single-founder build: the eight-function structure is what stops "I built it, therefore it's secure/architecturally sound/UX-complete" from becoming true by assertion.

Two build-specific agents, plus one additive standards file, are **specializations of existing functions, not a ninth**:
- A **privacy-auditor** agent (invoked on any diff touching persistence, sync, networking, or a new integration) is Security's signature, operationalized for builds with real personal data.
- An **architecture-reviewer** agent (invoked when a change introduces a new resource, service, or data flow) is Enterprise Architecture's signature, operationalized the same way.
- **`ai-model-standards.md`** (Part 4, additive — only when a capability ships a trained or fine-tuned model) is a joint specialization of Enterprise Architecture's and Security's signatures, the same framing as the two agents above.

Naming them separately in tooling is fine and often clearer; don't let that tempt you into treating them as extra, optional functions beyond the eight.

### Control guarantees

- **Non-negotiables are named, not implied** — stated once in the Charter's opening section, the first thing Claude reads before writing code.
- **The audit trail is the commit history.** No separate governance doc that can quietly drift from what's actually built.
- **Root-level changes require every signature's sign-off.** A single squad updating its own capability spec is fast and routine, no ceremony required. Changing the Charter itself, the standing technology default, or the cross-squad change-control rule is a charter amendment — recorded with a one-line rationale, signed off (even if that's one person confirming it against all eight files in turn) before it takes effect.
- **Compliance mapping is explicit.** Every security control maps to a named external framework the system is actually held to — not asserted as "best practice."

---

## Part 2 — The Operating Model, Simulated for One or Many

### Two ownership axes

The eight functions are owned **by function** and apply **horizontally** — Security's rules about data classification apply to every squad equally, never re-derived per squad. What scales past one team is a second, **vertical** axis: ownership **by squad/capability**, so each squad (real or simulated) moves independently without silently reaching into another's territory.

### The pattern, real or simulated

Each squad — one person context-switching, or an actual separate team — gets:

- **Its own capability spec**, written in the same buildable/testable style as the global Business/Product file, scoped to just that squad's territory.
- **Its own gap log**, seeded and updated by that squad alone — never negotiated into one shared, contested, org-wide list.
- **A path-scoped instructions file** (`.claude/instructions/` if used, or a documented convention if not) that triggers only on that squad's own code paths, and requires anything reaching outside them to be proposed and confirmed first, citing the spec that authorizes it.

### The cross-squad rule — applies even when you're the only person

> A change that touches a path outside your current squad's folder is a cross-squad decision. It must be proposed and confirmed — citing which squad's spec authorizes it — before it's built, never built first and reconciled after.

For a solo build, "propose and confirm" means: stop, name explicitly which simulated squad's territory you're about to enter and why, and record that decision (a line in the gap log, a commit message, an ADR) before writing the code. The mechanism is what prevents scope bleed and undocumented drift; it doesn't stop mattering just because there's no second person to ask.

### Sequencing phases like MVPs, even for one system

1. List every simulated squad's capability set (from Part 0 step 5).
2. Draw the real dependency graph between them — what has to exist before what else is meaningful to build or demo.
3. Group into phases (MVP #1, #2, #3...) such that each phase is independently demoable and proves something real, not partial credit toward something invisible.
4. Each phase gets an explicit in-scope list, an explicit out-of-scope list (deferring something on purpose is a decision, not an oversight — say so), a Definition of Done, and a demo script that a stranger could follow to verify the phase actually works.
5. One phase at a time. A phase doesn't start until the prior phase's Definition of Done passes with evidence, not until it "seems basically done."

### The one-capability-at-a-time discipline

Never implement more than one screen, endpoint, or capability in a single Claude-assisted pass without a Definition-of-Done checkpoint in between. This is the single biggest lesson carried forward from every build this framework is drawn from: a fast, capable Claude session drifting from its own spec is caught early by this pacing discipline, and caught expensively — or not at all — without it.

### Routing requests, and running squads in parallel

Nine protocols put this discipline into day-to-day use. Each has a short version in `CLAUDE.md` and a full version in `docs/`:

- **Natural-Language Intent Auto-Routing** (`docs/Intent-Auto-Routing-Protocol.md`) sorts every request into one of three tiers before anything is touched: Tier 1 (copy, polish, a bug inside one squad) is fixed in one pass with a failing-first test; Tier 2 (a new feature or screen) goes through `/new-capability`, `/spec-check`, `/build-capability` and `/dod-check`, pausing only for wireframe approval, a real architectural doubt, or cross-squad impact; Tier 3 (the charter, security or data classification, a shared contract) stops before any code until the owner approves an ADR or charter amendment. When in doubt, the higher tier wins.
- **Parallel Squad Worktree Orchestration** (`docs/Parallel-Squad-Worktree-Orchestration.md`) says when one-capability-at-a-time can run as several squads at once: one subagent per squad in its own git worktree, at most four, only with approved specs, disjoint paths, no dependencies between tasks and no shared-contract change; shared contracts are built alone first; branches merge back one at a time in dependency order with tests after each. Its second case is `/dod-check`'s four read-only reviewers running in parallel.
- **QA Triage & Pipeline Insertion** (`docs/QA-Triage-Protocol.md`) decides what happens to a finding that arrives mid-work: an active gate is never interrupted unless the finding loses data silently or blocks the step; each finding is classified P0 (next commit), P1 (the upcoming step that covers it, added to its acceptance criteria and gates) or P2 (backlog), sanitized against the project's naming, legal and architecture rules, and logged in `QA_BACKLOG.md` from `templates/QA_BACKLOG.md`; no P0 or P1 closes without a regression test that recreates it.
- **Project Plan Tracking** (`docs/Project-Plan-Tracking.md`) keeps one plan by day, private to the project: sizes come from finished steps of the same kind, never from hope; each new request is routed, sized and placed, and the report that logs it says how far it moves the end of the queue; slips are written down with their reason; the plan never changes scope or shortens a gate. `/plan` does the daily update.
- **Backlog Review** (`docs/Backlog-Review.md`) looks between the other protocols, on a schedule, for work that was approved and never scheduled, scheduled into a step that closed without it, or called done without proof. A script compares every approved spec with the live plan each day; an independent `backlog-reviewer` traces the owner's own requests forward to the code each week and before a milestone. It reads and reports; only the owner drops an item.
- **Process Efficiencies** (`docs/Process-Efficiencies.md`) keeps a build moving without losing control of it. Tier A decisions (architecture, data migrations or deletions, pricing, security and legal rules, new wireframes) are always asked first. Tier B choices (low-risk wording, layout polish, test-harness changes) take the safest charter-compliant option and are listed together in one checkpoint digest. GUI suites start with a preflight for system dialogs and run in a scheduled window, with the display kept awake only for the run. Guardrail tests scan strings, licences, storage paths and architecture rules on every commit. Every new or changed view gets a no-overlap frame check, plus a 5-minute device smoke pass after each UI milestone. Imports, migrations and template edits copy first and never overwrite silently.
- **Keeping Work Moving** (`docs/Keeping-Work-Moving.md`) limits what one problem can cost. A failed test holds only the delivery it guards while the other lanes continue; a cause not found in an hour means a build without the suspect change starts its full tests; finished work merges in small batches; a scheduled script reports any lane that has gone quiet; and everything the owner must approve or do by hand is rehearsed and asked before they leave. No test is removed or loosened.
- **Release Testing** (`docs/Release-Testing.md`) sets two bars. A UAT release may go to the owner and invited testers with known small problems, each described in plain words and accepted by the owner for that build. A production release has no failing test, no critical finding, a clean install and an upgrade proved with realistic data, and all eight signatures. What counts as critical is written down before release day. It also sets when to run what: targeted tests and a smoke check for each change, the complete set for a critical area, and the full suites nightly and before production. A suite that did not run is reported as not run, never as passed.
- **Working Prototypes** (`docs/Working-Prototypes.md`) lets the owner use a design before it is built. When a design has to be used to be judged, a small throwaway prototype goes with the draft wireframe: a web app, a PC app, a phone app, or a service with canned answers. The task it is about really works, with made-up data. It opens as the first release, and says where it runs, what is a stand-in and what it can't show; `scripts/prototype-check.py` finds what the label leaves out. Trying isn't approving: the yes names the prototype's number and what it covers, the wireframe is updated to match, and the product is built from the wireframe, never from the prototype's code.

---

## Part 3 — Folder Structure and Tooling

### 3.1 Root layout

```
/<project-root>
  CLAUDE.md                          <- root pointer, loaded automatically every session
  .claude/
    commands/
      spec-check.md                  <- read the spec before writing code for a named capability
      dod-check.md                   <- walk the Definition of Done, evidence not assertion
      new-capability.md              <- scaffold a brand-new capability consistently
      adr.md                         <- record an architecture decision when one is made
      build-capability.md            <- one screen/endpoint/flow per pass
      plan.md                        <- the daily plan update, or a new request placed in it
      working-prototype.md           <- a prototype of a draft design that the owner can try, before any product code
      backlog-review.md              <- groom the backlog, then find approved work with no place
    agents/
      spec-reviewer.md                <- independent audit of finished work against specs/
      architecture-reviewer.md        <- EA signature, operationalized: new resource/service/data-flow review
      privacy-auditor.md              <- Security signature, operationalized: persistence/sync/integration review
      qa-verifier.md                  <- QA/Verification signature, operationalized: the only reviewer that builds and runs tests
      backlog-reviewer.md             <- traces requests and approvals to the plan or the code; not a sign-off reviewer
  docs/
    Intent-Auto-Routing-Protocol.md          <- which tier a plain-language request is, and what each tier does
    Parallel-Squad-Worktree-Orchestration.md <- parallel squad subagents in worktrees; parallel read-only reviewers
    QA-Triage-Protocol.md                    <- what happens to a finding that arrives mid-work: P0, P1, P2
    Process-Efficiencies.md                  <- Tier A / Tier B and the checkpoint digest; four more process rules
    Project-Plan-Tracking.md                 <- the plan by day, and what each new request moves
    Backlog-Review.md                        <- the scheduled check that nothing approved is missing from the plan
    Keeping-Work-Moving.md                   <- limits on what one failure, or one prompt, can hold up
    Working-Prototypes.md                    <- trying a design before it is built, and what a prototype must say about itself
    Release-Testing.md                       <- what a UAT build and a production release each have to pass
  templates/
    README.md                                <- the template index
    QA_BACKLOG.md                            <- starter QA backlog table
    PROJECT_PLAN.md                          <- the plan by day: now, next, waiting, changes
    BACKLOG_REVIEW.md                        <- open findings, what is verified, when it was last reviewed
    CHECKPOINT_DIGEST.md                     <- the Tier B choices made in a step, in one list
    DEVICE_SMOKE_CHECKLIST.md                <- the 5-minute real-device pass after a UI milestone
    AWAY_CHECKLIST.md                        <- every approval and hands-on step, asked before the owner leaves
    UAT_REPORT.md                            <- what failed, in plain words, for the owner to accept or refuse
    RELEASE_SIGNOFF.md                       <- the evidence for one production release
    working-prototype.html                   <- a working prototype to copy: the label, the first-release switch, the facts
    PROTOTYPE_REVIEW.md                      <- what happened when someone tried a prototype, and what the yes covers
    test-map.json                            <- which tests each part of the code needs, read by test-plan.py
    lanes.json                               <- the lanes of work the idle alarm watches
  scripts/
    backlog-check.py                         <- lists approved specs the live plan does not name (test: test_backlog_check.py)
    idle-check.py                            <- reports a lane of work that has gone quiet (test: test_idle_check.py)
    test-plan.py                             <- turns a change's files into the tests to run (test: test_test_plan.py)
    prototype-check.py                       <- finds what a working prototype fails to say about itself (test: test_prototype_check.py)
    gui-preflight.swift                      <- finds a system dialog before an unattended GUI test run (macOS)
  specs/
    00-Charter/
      charter.md
      legal-disclaimers-and-consent.md      <- include whenever regulated/health/financial data is in scope
      standards/
        ea-standards.md                      <- governs the other seven
        strategy-standards.md
        business-capability-standards.md
        ux-standards.md                      <- additive, once real screens exist
        security-standards.md
        dev-standards.md
        qa-verification-standards.md
        infra-ops-standards.md
        ai-model-standards.md                <- additive, once a trained/fine-tuned model is in scope; joint EA+Security, not a ninth
    01-Business-Capabilities/
      business-capabilities.md
    02-Product-Architecture/
      <platform-architecture>.md
      <environment-and-provisioning>.md
    03-User-Experience/
      <user-experience-flows>.md
      wireframes/  (or a single wireframes.html — either is fine, be consistent)
      prototypes/                            <- additive: working prototypes, throwaway, never product code
    04-Data-and-Infrastructure/
      <data-and-infrastructure>.md
    05-Test-Data-Strategy/
      test-data-strategy.md
    06-Definition-of-Done/
      definition-of-done.md
    07-Feature-Specs/                        <- additive: cross-cutting features spanning more than one squad
      README.md
    Build-Procedure-<Squad>.md               <- one per simulated squad
    README-How-To-Use-This-Model-Spec.md
  runbooks/                                  <- additive: operational procedures (deploy, incident response, release)
  Build-Runbook.md                           <- the phased execution script
  QUICKSTART.md
  README.md
```

`07-Feature-Specs/` and `runbooks/` are additive: a build with no cross-cutting features yet, or nothing operational to run yet, doesn't need them — add them the moment either becomes real.

### 3.2 Web build defaults

Standing default stack (record the actual one in `dev-standards.md`; this is an example, not a mandate): **React + Vite (TypeScript)** frontend, a typed backend (e.g., **Java + Spring Boot**, or an equivalent), a managed cloud database. REST over JSON; no server-side rendering unless there's a specific reason.

- Backend package layout: `model/`, `schema/`, `repository/`, `service/`, `lifecycle/`, `security/`, `controller/`.
- Frontend layout: `pages/` (or `routes/`), `components/`, `api/`, `auth/`.
- Local dev data store: pick one deliberately and record it — a local substitute (e.g., local MongoDB behind a repository interface that's swappable to the real cloud store later) versus connecting directly to a real cloud dev instance are both legitimate; whichever is chosen, the choice and its rationale go in `04-Data-and-Infrastructure`, not left implicit.
- `/build-capability`: one screen (backend endpoint(s) plus its matching frontend page) per pass, matched exactly against its wireframe.

### 3.3 Mobile build defaults

**Standing default: native, not cross-platform, when the platform's exclusive capabilities are load-bearing.** If the list of platform-exclusive capabilities a system depends on is long enough that a cross-platform layer would spend its effort working around the platform rather than using it, default to native. Record the actual reasoning for the build at hand in `dev-standards.md`.

For an iOS build specifically, the standing default this process carries forward:

- **Language/UI:** Native Swift/SwiftUI only — no cross-platform runtime in the personal-data path.
- **Project scaffolding:** Generated via **XcodeGen** from a version-controlled `project.yml`, never hand-built through Xcode's GUI — the entire project structure stays plain text, diffable, and reviewable like any other code change.
- **Persistence:** On-device (e.g., **SwiftData**), syncing only through the user's own cloud-account-scoped private store (e.g., **CloudKit private database**) when personal or health data is involved. A backend, if one exists at all, never touches personal data — it's reference-data-only and, ideally, stateless/ephemeral.
- **Data classification is mandatory, not optional**, whenever any personal data is in scope: classify every data element (a simple A/B/C/D scheme works well — e.g., A = never leaves the device, B = device-direct to a third party, C = ephemeral reference-data round-trip, D = one explicitly logged, narrow exception) before writing the code that handles it. This classification scheme is Security's signature, operationalized for mobile, and belongs in `security-standards.md` as a required section for any build handling personal data — mobile or otherwise.
- **Auth for no-login apps:** Device attestation (e.g., Apple's **App Attest**) instead of user accounts, wherever that's sufficient.
- **Wearable/device integrations:** Device-direct — authenticate and sync straight to the vendor's own cloud, never proxied through or logged by any backend, each wrapped in a single manager class per integration point.
- **Reference-data backend, if one exists:** Thin, stateless services for anything that genuinely needs a backend — never anything touching personal data. Local development runs against emulated/local equivalents of the cloud services, not a live cloud dev environment, unless specifically verifying cloud-only behavior.
- **Minimum OS target:** Set by the earliest version of the persistence/sync framework actually chosen — record this explicitly in `dev-standards.md`, don't leave it implicit.
- **Build-capability discipline:** One SwiftUI screen or flow per Claude-assisted pass, matched against its wireframe.
- **privacy-auditor** invoked on any diff touching persistence, sync, networking, or a new integration. **architecture-reviewer** invoked when a change introduces a new cloud resource, service, or data flow.

---

## Part 4 — The Eight Functions, Concretely

Each file: purpose, skeleton, ownership/cadence. Fill in the bracketed parts for the system at hand; don't leave a file unfilled just because a build is small.

### 1. Enterprise Architecture & Governance — `ea-standards.md`

Governs the other seven: convenes any root-level Charter change and holds the standing plan the other seven's routine work operates against. That's not authority to override another function's own domain — Security still owns security, Product still owns product — it's accountability for the coherence of the whole system across all seven other domains.

```markdown
# Enterprise Architecture Standards

## Canonical data models
(The one shared shape for each core concept in this system — not a
different shape per squad or per screen.)

## Integration contracts
(How internal components and external services talk to each other —
required interfaces, versioning, deprecation policy.)

## Non-negotiable architecture rules
(e.g., "no direct writes from a route/view — every write goes through
one shared service/transition layer.")

## Owned by
Enterprise Architecture & Governance (or: the founder/lead, wearing
this hat). Reviewed every [cadence]. Amendments require this
function's sign-off plus notice to the other seven.
```

### 2. Strategy & Executive Intent — `strategy-standards.md`

Owns something upstream of Product: *why* the business is doing this project at all, what competitive position it's meant to serve, and what an executive sponsor actually meant when they greenlit it. A capability can satisfy every other function's standards file and still fail this one if it's quietly drifted from the strategic intent that justified building it in the first place.

```markdown
# Strategy & Executive Intent Standards

## Business strategy and market position
(Why this system exists from the business's point of view — the
competitive position it's meant to serve, not the feature list.)

## Executive sponsorship and intent
(What the executive sponsor actually meant when this was greenlit —
captured as a real, checkable artifact, not left to survive only in a
kickoff meeting nobody wrote down.)

## Drift detection
(How this file is checked against what's actually being built, so a
capability that satisfies every other standards file perfectly but has
quietly drifted from why it was funded gets caught here, not months
later.)

## Owned by
Strategy / Executive sponsor (or: the founder/lead, wearing this hat).
Reviewed every [cadence], and any time a capability's actual behavior
is compared against this file's stated intent.
```

### 3. Business/Product — `business-capability-standards.md`

```markdown
# Business Capability Standards

## Capability inventory
(What the system does today, and what it's adding — enumerated at the
capability level, not the feature or screen level.)

## Domain rigor
(Standards this system's rules must align to, and where they
deliberately diverge and why.)

## Acceptance framing
(How a capability's requirement is written so it's directly buildable
and directly testable — not prose an engineer has to interpret.)

## Owned by
Business/Product (or: the founder/lead, wearing this hat). Reviewed
every [cadence], and any time a real gap is found between documented
and actual behavior.
```

### 4. UX — `ux-standards.md` (additive)

```markdown
# UX Standards

## Personas and journeys
(Who uses each screen/flow and what they're trying to accomplish.)

## Resilience and error-handling expectations
(How a screen/flow behaves under real conditions — direct link, app
relaunch, offline, permission denial — not just the happy path.)

## Accessibility and platform requirements
(Accessibility targets, supported devices/OS versions,
internationalization needs — stated per screen, not assumed.)

## Wireframes
A screen or flow is not buildable until its wireframe exists — this is
what `/build-capability` is matched against. A wireframe is a spec
artifact, not a visual nicety, and it must specify:

- **Named regions** for every distinct area of the screen (e.g.,
  `header`, `summary-card`, `line-items-list`, `primary-action`) —
  named so both the spec and the code can refer to the same region by
  the same word.
- **Data bindings per region** — what real data populates it, sourced
  from which capability/model, not placeholder text.
- **States** the region/screen must render — empty, loading, error,
  populated, and any capability-specific state — not just the happy
  path, consistent with the resilience expectations above.
- **Actions available from the screen** — every button/gesture that
  triggers a transition, and what it triggers.

Acceptable formats (pick one per build and stay consistent): a
per-screen markdown description using the structure above, a per-screen
SVG/image mockup with the same information captured in an adjacent
markdown file, or a single consolidated `wireframes.html` covering
every screen. Low fidelity is fine — this is a specification of
regions, bindings, states, and actions, not a visual design pass.
What's not acceptable is a screen being built with no wireframe at all,
or a wireframe that only shows the happy-path state.

## Working prototypes
When a design has to be used to be judged, a
working prototype goes with the draft wireframe, and says where it runs,
what is a stand-in and what the first release will have. The approved
wireframe stays the thing that is built. See docs/Working-Prototypes.md.

## Owned by
UX (or: the founder/lead, wearing this hat). Reviewed every [cadence],
and before the first screen of any new capability is built. Additive:
a build with no real screens yet doesn't need this file.
```

### 5. Security — `security-standards.md`

```markdown
# Security Standards

## Data classification
(Every category of data this system touches, and exactly what's
allowed to happen to each category — required for any system handling
personal, health, or financial data. See Part 3.3's A/B/C/D pattern
for a starting scheme.)

## Identity and access
(Auth mechanism — accounts, device attestation, or both — and exactly
what each role/device is scoped to see or do.)

## Audit and logging requirements
(What has to be logged, in what format, for how long — and, just as
important for a privacy-sensitive system, what must never be logged.)

## Framework mapping
(How these controls map to the external frameworks this system is
actually held to. See the companion `docs/Regulatory-Assessment.md`
for the standing mapping this process carries forward, and update it
here with the system-specific citation — not a restatement of that
document.)

## Owned by
Security (or: the founder/lead, wearing this hat). Reviewed every
[cadence]. Any change to data classification, identity, or access
scoping requires this function's sign-off before merge, no exceptions.
```

### 6. Development/Engineering — `dev-standards.md`

```markdown
# Development / Engineering Standards

## Required patterns
(e.g., all state transitions go through one shared function; no
direct writes that bypass it.)

## Non-functional requirements
(Performance, scalability, and error-handling expectations that apply
regardless of which capability is being built.)

## AI-assisted development practices
(How the builder directs Claude, what output must be reviewed
before merge, and what "reviewed" actually means.)

## Standing technology defaults
(The named default stack(s) for new builds of this platform type —
see Part 3.2/3.3. Changing this section is a charter amendment,
not a per-project choice.)

## Owned by
Development/Engineering (or: the founder/lead, wearing this hat).
Reviewed every [cadence]. This is the file kept current as part of
the technical lead's role, operationalized through the tooling in
Part 3.
```

### 7. QA/Verification — `qa-verification-standards.md`

```markdown
# QA / Verification Standards

## Acceptance criteria format
(How acceptance criteria are written so they're checkable — ideally
by an automated or AI-assisted process, not just eyeballed.)

## Required evidence per change
(e.g., a before/after data diff for migrations, a passing test suite,
a screenshot or recording for UI changes.)

## Verification of AI-assisted work, specifically
(What extra scrutiny applies before Claude-generated code or
Claude-extracted specs are trusted — a second independent pass, a
subagent audit, optionally a cross-model check — see
docs/Cross-Model-Verification.md.)

## Owned by
QA/Verification (or: the founder/lead, wearing this hat). Reviewed
every [cadence]. Any change to what counts as "done" requires this
function's sign-off, since the Definition of Done is built from this
file.
```

### 8. Infrastructure & Cloud Operations — `infra-ops-standards.md`

Engineering owns how the application code is built; it doesn't, on its own, own what the system costs to run, how it scales under real load, or its uptime commitment. This function makes the cost ceiling a real, named line — traded off explicitly against the performance and scale targets next to it — instead of a surprise discovered from a cloud bill after launch. It also owns the review of infrastructure-as-code (Terraform, Pulumi, or equivalent) on its own terms, not folded silently into Engineering's own pull requests.

```markdown
# Infrastructure & Cloud Operations Standards

## Cost ceiling
(The system's TCO target — "this should not cost more than $X/month" —
as a real, named constraint, traded off explicitly against the
performance and scale targets below, not discovered from a surprised
cloud bill after launch.)

## Deployment and scaling
(How the system deploys, and how it scales under real load —
horizontal/vertical, autoscaling triggers, capacity limits.)

## Reliability and uptime
(The uptime commitment this system is actually held to, and the
SRE/on-call practices that back it.)

## Infrastructure-as-code review
(Infrastructure code — Terraform, Pulumi, or equivalent — is reviewed
under this function specifically, not folded silently into
Engineering's own pull requests as an implementation detail nobody
with cost or capacity accountability ever looks at.)

## Owned by
Infrastructure / Cloud Operations (or: the founder/lead, wearing this
hat). Reviewed every [cadence]. Any change to the cost ceiling,
deployment topology, or uptime commitment requires this function's
sign-off.
```

### AI / ML Model Governance — `ai-model-standards.md` (additive, tier-independent +1)

```markdown
# AI / ML Model Standards

## Model inventory
(Every AI/ML component in this system, in-house or vendor-supplied,
with a one-line description of what it does and which capability owns
it. A build with no trained or fine-tuned model anywhere in scope
doesn't need this file at all — the moment one capability includes
one, this section is the first thing filled in, not an afterthought.)

## Risk tier
(Per inventoried model: the degree of automated decisioning it
performs and its potential for consumer or financial harm, scored the
same deliberate way data gets an A/B/C/D classification in
security-standards.md.)

## Training data lineage
(Where a model's training data came from, who authorized its use, and
whether it's sourced internally from the system's own data or
externally from a third party. Distinct from, and in addition to, the
data classification in security-standards.md.)

## Development and validation
(Model documentation, development standards, and bias/disparate-impact
testing methodology, plus independent validation before a model ships.)

## Monitoring and drift
(How a live model's performance and fairness are tracked after
deployment — drift thresholds, alerting, and the cadence of
re-validation. Point-in-time Definition-of-Done evidence is not
sufficient here; this section requires an ongoing check.)

## Explainability
(How a specific model output is explained, in plain terms, to the
person it affected — distinct from spec traceability.)

## Third-party model and data vendor due diligence
(For any vendor-supplied model or training data: what the vendor's
model actually does, what data it processes, audit rights, and
concentration risk.)

## Owned by
Jointly, Enterprise Architecture & Governance and Security — a
specialization of both existing functions, not a ninth. Additive: a
build with no trained or fine-tuned model in scope doesn't need this
file. The moment a capability includes one, this file is filled in
before that capability ships, not retrofitted after.
```

### Definition of Done — `definition-of-done.md`

```markdown
# Definition of Done

Before any change is considered complete, confirm:

- [ ] Architecture & Governance: conforms to canonical data models and
      integration contracts (ea-standards.md)
- [ ] Strategy: matches the executive/strategic intent this capability
      was funded for, no undetected drift (strategy-standards.md)
- [ ] Business: matches the documented capability exactly, no
      undocumented behavior introduced (business-capability-standards.md)
- [ ] UX (if real screens exist): matches persona/journey/resilience
      requirements (ux-standards.md)
- [ ] Security: required controls verified and logged, data
      classification respected, mapped to the applicable framework
      (security-standards.md)
- [ ] Engineering: follows required patterns and non-functional
      requirements (dev-standards.md)
- [ ] Verification: required evidence attached per
      qa-verification-standards.md
- [ ] Infrastructure & Cloud Operations: within the cost ceiling,
      deployment/scaling and reliability commitments met
      (infra-ops-standards.md)
- [ ] AI/ML model governance (if a trained or fine-tuned model is in
      scope): model inventoried, risk tier assigned, and every
      applicable section of ai-model-standards.md complete
- [ ] The gap log reflects the current, real state — not the intended
      state
- [ ] Squad boundary: every path touched belongs to this change's own
      squad, or paths outside it were proposed and confirmed first
```

---

## Part 5 — Where This Sits, and Why It's Not Just "Adopt a Packaged Tool"

Several well-resourced, independent efforts have converged on "write the spec first, verify against it, don't let the agent freelance" within about a year of each other — GitHub's Spec Kit, OpenSpec, BMAD-METHOD, AWS's Kiro, and others. That convergence is real evidence the underlying idea is sound. It is not evidence that any one of them is the settled answer yet: each is under two years old, several under one, and each has made a specific, opinionated bet — Spec Kit means adopting its command set and file layout, BMAD means adopting its 12-agent persona roster, OpenSpec means adopting its fixed state machine, Kiro means adopting its entire IDE. None of them, as of this writing, has an answer for federated ownership by function, or for a build simulating multiple squads under one shared governance model, or for a personal or small-team builder who needs the discipline of eight independent functions without the payroll of eight people.

That's the specific gap this process fills. The Charter and its eight standards files are the source of truth — everything under `.claude/` is a translation layer underneath, never the thing itself. This repository's *tooling* commits specifically to Claude Code — the commands, subagents, and `CLAUDE.md` root pointer are Claude Code's own mechanisms — but the *process* does not. Independently-built implementations of this same eight-function discipline already exist against other tooling (a GitHub Copilot-based version, using Copilot's own custom-agent configuration, is one), and nothing about the Charter, the standards files, or the Definition of Done depends on which vendor's agent is reading them. Going deep on one tool's translation layer here is a deliberate trade against maintaining several shallow ones at once — not a claim that the discipline itself is Claude-exclusive. A team adopting this process on a different tool should port the Charter and standards files as-is and rebuild only the `.claude/` translation layer as that tool's own equivalent (custom commands, custom agents, prompt files — whatever the tool calls it).

---

## Adoption Checklist

1. Copy this repository's root files (`CLAUDE.md`, `.claude/commands/`, `.claude/agents/`, `specs/00-Charter/standards/*`) into the new project's root.
2. Run Part 0's Quick Start sequence in order, in a Claude Code session opened directly in that project's real folder — not a scratch space — so the session and the files it produces are the same thing from the first command.
3. Fill in Part 4's eight standards files for real, even in a one-person build — don't leave any blank (plus the additive `ai-model-standards.md`, which only applies once a capability ships a trained or fine-tuned model).
4. Simulate squads per Part 2, sequence phases per Part 2's method, and write the phased Build-Runbook.
5. Confirm the Definition of Done is assembled from all eight functions before Phase 1 starts.
6. Whenever this process is extended — a new build type beyond web/mobile, a new standing default — write down the addition the same way this document does, so the next build starts from the update instead of rediscovering it independently.
7. Before a governance body, CISO, or examiner review, also read `docs/Regulatory-Assessment.md` — not required to run a build, but the artifact that document is written for.
8. Optionally, once a build's Definition of Done needs to hold up to outside scrutiny, set up cross-model verification (`scripts/cross-model-verify.sh`, `docs/Cross-Model-Verification.md`) — a reinforcement of the QA/Verification signature's independence, not a requirement for any build.

---

## Next steps for this repository specifically

This README is the complete specification for Charter-Driven Development. The commands, the four agents, the charter and the standards templates are complete and generic, and the two operating protocols are written. What remains is per-project:

- The `specs/` subfolders 01 through 07 hold placeholder READMEs; real content gets written when someone runs Part 0 against an actual system, not in this template repo itself.

**Status:** the commands, the four agents (including `qa-verifier`), the charter and the standards templates now carry complete, generic, fill-in-the-blanks content, and the two operating protocols are in `docs/Intent-Auto-Routing-Protocol.md` and `docs/Parallel-Squad-Worktree-Orchestration.md`. They are ready to copy into a new project per the Adoption Checklist.
