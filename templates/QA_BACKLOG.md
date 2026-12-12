# QA backlog

Sorted by the QA Triage & Pipeline Insertion Protocol (`docs/QA-Triage-Protocol.md`):
**P0** silent data loss, a crash or a wrong-target write, fixed at the start of the next commit or step; **P1** a gap an upcoming step
covers, added to its acceptance criteria and gates; **P2** non-blocking. No P0 or P1 closes without an automated test that recreates
it and fails without the fix. Notes are sanitized against the project's naming, legal and architecture rules before they are logged.

| ID | Priority | Summary | Target Step | Regression Test | Status |
|---|---|---|---|---|---|
| QA-1 | P0 | <what happened, in the user's terms, and what should happen> | <next commit or step> | <test name, or "to write"> | Open |
| QA-2 | P1 | <the gap> | <the upcoming step that covers it> | <test name, or "to write"> | Open |
| QA-3 | P2 | <the improvement> | Backlog | <test name, if behavior changes> | Open |

Status is one of: Open, Waiting (blocked on something named), Done (with the commit), Won't do (with the owner's reason).
