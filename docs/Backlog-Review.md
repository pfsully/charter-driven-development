# Backlog Review

A build loses approved work quietly. The owner says yes to a spec, the spec is marked Approved, a row says "Proposed" in one table and
"goes with module 6" in another, module 6 ships without it, and every document still looks right. Nobody notices until the owner asks
where it is. The other protocols each look at one thing: routing at a request, triage at a finding, the plan at dates, the Definition
of Done at a finished piece. This one looks **between** them, on a schedule.

## 1. Five states, and the gaps between them

| State | The evidence that proves it |
|---|---|
| **Asked** | The owner's message or a finding, with its date |
| **Approved** | The status line of its spec, wireframe or ADR, with the owner's yes |
| **Scheduled** | A row in the **live** part of the plan |
| **Built** | The code and a test that names it, on the branch the plan calls current |
| **Delivered** | A signed Definition of Done, in a build the owner can open |

An item has the state it can prove, never the one a document claims for it. What usually goes missing sits in a gap:

- **Asked, never written down:** a request answered in conversation with no row anywhere.
- **Approved, not scheduled:** the most expensive gap, because the owner believes it's coming.
- **Scheduled into something finished:** its row names a step or module that has closed without it.
- **Approved bigger than scheduled:** a revision grew the item ("12 templates" became "30"), and the plan still has the first size.
- **Built in part:** the visible half shipped and the row says "Partly"; nobody scheduled the rest.
- **Built, not delivered:** merged to a side branch, switched off, or on one machine only.
- **Waiting on nobody:** a question the owner never saw, or an answer nobody acted on.

## 2. Two passes: groom, then review

**Groom** keeps the backlog usable. For each open item: one owner-readable sentence, an ID, a priority, where it came from, what it
needs first, a rough size, and the step it belongs to. Merge duplicates (keep both IDs), split anything that is two capabilities, and
name the later decision wherever two disagree. An item untouched for 30 days goes to the owner as keep, defer or drop. Grooming never
deletes a row and never drops an item: only the owner does that, and the row stays with their reason.

**Review** checks that the groomed picture is true. It is done by someone who didn't build the work or write the plan: the
[`backlog-reviewer`](../.claude/agents/backlog-reviewer.md) agent, or a separate session. It starts from the owner's own words and
approvals and works forward to the code, never backward from the plan, because a missing item is invisible from the plan.

## 3. The mechanical part

[`scripts/backlog-check.py`](../scripts/backlog-check.py) reads the status line of every spec, wireframe and ADR and lists the approved
ones that the live plan doesn't name. It has no dependencies, changes nothing, and exits 1 when something is unplaced. It also lists capabilities marked "Partly" built whose remainder the plan doesn't name. Three conventions
make it work:

1. **A status line** near the top of each spec, state first, then date: `**Status: Approved** (the owner, 2026-01-31)`. The ID is in
   the title.
2. **A marked live plan.** Wrap *Now* and *Next* in `<!-- live -->` and `<!-- /live -->`. Leave *Waiting* outside, so an approved item
   keeps being listed until it has a real place. Old tables kept for history name
   everything that was ever planned, so without the markers a stale mention hides a real gap.
3. **An item's own row is the truth.** A row in another item's name that mentions it closes nothing.

The script finds what has an ID and a status line. It can't see a request that was never written down, a revision that grew, or a
"done" that isn't. Those are the reviewer's job.

## 4. When it runs

| When | What | Who |
|---|---|---|
| **Every approval** | The same change that marks a spec Approved gives it a plan row, or a dated line in *Waiting* that the check keeps listing | Whoever records the approval |
| **Daily,** with the plan update | The script, and any approval from that day | The session that keeps the plan |
| **Weekly,** and before a milestone or release | The full `/backlog-review`: groom, then review everything since the last one | An independent session or agent |
| **When a module or step closes** | Every open row that names it is placed again before it closes | The session closing it |

Put the weekly run on a schedule that starts itself. A check that depends on someone remembering it is the same failure it exists to
catch. It reads only, so it can run beside a build, and it never stops a gate.

## 5. What it produces

One short report, exceptions first: what has no place, what the owner must decide, what was claimed done and isn't. "Nothing missing"
is a valid report and says what was checked. Findings go to the one session that edits the plan; the reviewer never edits the plan, so
there's still one writer. The open findings and the date and commit last reviewed are kept in
[`BACKLOG_REVIEW.md`](../templates/BACKLOG_REVIEW.md), so the next run starts where this one stopped, and a finding still open on its
second review goes to the owner by name.

The review never approves, schedules, re-orders or drops anything by itself. It places what already has the owner's yes, and asks about
the rest.

## 6. Lite tier

One list and one person: once a week, read back your own approvals since last time and point at the line in the plan for each one. The
script works on a single folder of specs.
