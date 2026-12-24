---
description: Groom the backlog, then check that everything the owner asked for or approved has a place, and that "done" is true
argument-hint: "[daily | weekly | a date or commit to review from; default: since the last review]"
---
Review the backlog: $ARGUMENTS

Follow `docs/Backlog-Review.md`. This command reads and reports. It writes only `BACKLOG_REVIEW.md` (from
`templates/BACKLOG_REVIEW.md`) and grooming edits to the backlog, never code, the plan, a spec's status or a charter.

1. **Scope.** Read `BACKLOG_REVIEW.md` for the last review's date, commit and open findings. Name the branch the plan calls current, and
   review that one. If newer work exists only on another branch or machine, say so.
2. **Run the script** with this project's paths, and keep its output:
   `python3 scripts/backlog-check.py --specs <spec folders> --plan <plan> --backlog <backlog> --done <inventory and gap logs>`.
   For `daily`, report its first two sections and any approval made today, and stop here.
3. **Groom** the open rows: one plain sentence, ID, priority, source, what it needs first, size, step. Merge duplicates, split doubles,
   list anything untouched for 30 days. Delete nothing.
4. **Review.** Start `backlog-reviewer` with the scope, the script's output and where the owner's requests and decisions are kept. It
   works from the owner's words to the code. Check the evidence behind each finding yourself before reporting it.
5. **Hand over.** Send the additions to the session that keeps the plan, as rows ready to paste, each with its ID, source, size and
   suggested place. Ask the owner only about what needs a decision, once, together, each with a recommendation.
6. **Record** the date, commit, findings and what was verified in `BACKLOG_REVIEW.md`.

```
BACKLOG REVIEW  <from> to <to>, commit <hash>
Approved, no place:        <ID, what, approved when, suggested place>
Placed in a closed step:   <...>
Grew since it was planned: <...>
Claimed done, not proven:  <...>
Asked, never written down: <...>
Still open from last time: <...>
Needs the owner:           <question, recommendation>
Checked: <counts>          Not checked: <what, and why>
```
