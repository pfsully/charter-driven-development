# Project Plan Tracking

Requests keep arriving while a build is under way: new modules, new screens, findings from a hardware test. Each one is routed
(Intent Auto-Routing) and, if it's a finding, triaged (QA Triage). This protocol answers the question that's left: **when will it be
done, and what moves when something new comes in?** It keeps one plan, by day, that the owner can read in a minute and that never
changes without saying why.

## 1. One plan, by day

One file, `PROJECT_PLAN.md`, started from [templates/PROJECT_PLAN.md](../templates/PROJECT_PLAN.md), kept with the project (not
in a public repository: dates, scope and priorities are the owner's business). It has four parts:

1. **Assumptions:** who builds, working days, how long a step takes here (measured, not hoped), what runs overnight, holidays.
2. **Now:** this week, one row per day: the work, and what the day ends in (a signed step, a pushed branch, an approved wireframe).
3. **Next:** the queue after this week, one row per step or module, with a date range and a note on what it needs first.
4. **Waiting:** requests accepted but not yet placed in the queue, each with what it needs first and a rough size.

Keep *Now*, *Next* and *Waiting* between the `<!-- live -->` markers, and move a superseded table out of them. Anything the owner approves
gets its row the same day; [Backlog Review](Backlog-Review.md) checks that it did.

## 2. Sizes come from the record, not from hope

- A **step** is the whole cycle: spec check, build, package tests, platform tests, the Definition of Done's sign-off, fixes, and the
  re-sign. Estimate the cycle, not the coding.
- Size each item against steps of its kind already finished: a small capability, a screen with a wireframe, a module, a sign-off round
  with fixes. Write the measured averages in the plan's assumptions, and update them as the record grows.
- Past two weeks, say the dates are rough (±30% is honest). Never give a single date for something not yet specified.
- Work that waits on the owner (a wireframe approval, a hardware test, a merge decision) is shown as waiting on them, with the date it
  was asked, so a slip is visible as theirs or the build's.

## 3. A new request moves the plan, openly

When the owner adds something:

1. Route it (Tier 1, 2 or 3) and, for a finding, triage it (P0, P1, P2).
2. **Give it a size and a place:** a P0 goes first; a P1 joins the step that covers it, and that step grows; a new capability or module
   goes where the owner places it in the queue, or into *Waiting* until they do.
3. **Say what it pushes:** the report that logs it names the size and the new date of the last item in the queue ("adds about 5 days;
   the queue now ends about <date>"). Nothing is squeezed in silently, and no step is shortened to make room (gates keep their length).
4. When the queue grows faster than it's built, say so, and offer the owner a choice: re-order, defer, or drop.

## 4. Kept every day

At the end of each working day, mark each row ✓ done, ✱ in progress or ○ not started; write each finished step's real start and
end beside its estimate; move what slipped, with one line on why. The difference between estimate and actual feeds the sizes in §2.
The plan is a document, never a gate: it never stops a step, and a step is done by its Definition of Done, not by its date.

## 5. Where it fits

- **Charter:** the plan never changes scope; the charter and the owner's decisions do. A date can't overrule a gate.
- **Intent Auto-Routing** decides what a request is; this protocol decides when it happens.
- **QA Triage** decides a finding's priority; this protocol shows what that priority costs in days.
- **Backlog Review** checks, on a schedule, that everything approved is in this plan and that done is true.
- **Checkpoint digest** (Process Efficiencies): the day's plan update can ride in the same report.
