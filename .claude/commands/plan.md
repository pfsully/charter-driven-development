---
description: Update the project plan by day, or place a new request in it and say what it moves
argument-hint: "[a new request to place, or nothing for the daily update]"
---
Request: $ARGUMENTS

Follow `docs/Project-Plan-Tracking.md`. The plan is the project's `PROJECT_PLAN.md` (from `templates/PROJECT_PLAN.md`); if there is
none, make it from the charter's queue, the backlog and the open branches, and ask the owner to check the assumptions.

1. **Read the record:** the plan, the QA backlog, the open branches and their last commits, and the sign-offs since the last update.
2. **Daily update (no request):** mark each row ✓ / ✱ / ○; write each finished step's actual days beside its estimate; move what
   slipped, with one line on why; refresh the measured sizes in the assumptions.
3. **A new request:** route it (Tier 1/2/3) and, for a finding, triage it (P0/P1/P2). Size it against finished steps of its kind; place
   it (P0 first, P1 in the step that covers it, anything else where the owner places it, or *Waiting*); add a row to *Changes* with its
   size and the date the queue now ends.
4. **Check for gaps:** run `scripts/backlog-check.py` (`docs/Backlog-Review.md` §3) and place anything approved that has no row.
5. **Change nothing else.** The plan never changes scope, shortens a gate, or starts work.

Report: what's done since last time, what slipped and why, today's and tomorrow's rows, the new end of the queue, and any decision
only the owner can make (an order, a deferral).
