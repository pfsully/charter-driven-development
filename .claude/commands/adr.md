---
description: Record an architecture decision for the owner to accept
argument-hint: "<the decision to be made>"
---
Decision: $ARGUMENTS

Record a decision when it is being made, not as a summary afterwards. Use this for a change to a module dependency, a shared contract, a canonical data model, a file or wire format, a third-party dependency, a running cost, the standing technology default, or how the system is deployed. See README.md Part 1, "Control guarantees".

1. **Already decided?** Check the charter, the phase build guides, and `specs/02-Product-Architecture/adr/` for a decision that already settles it. If one does, cite it and stop.
2. **Read the code** the decision concerns. State facts, with file names. Do not guess.
3. **Write** `specs/02-Product-Architecture/adr/NNNN-<short-name>.md` (the next free number), on one page, with these headings:

   - **Status:** Proposed, and the date
   - **Question:** the decision to be made, in one or two sentences
   - **What is fixed:** charter clauses, standards rules (by ID) and facts that constrain the answer
   - **Options:** at least two real ones, each with its cost, risk and what it rules out
   - **Recommendation,** and why it wins
   - **Standards touched:** which of the eight standards files (and `ai-model-standards.md`, if relevant) change or are tested by this decision
   - **If accepted:** what changes, the migration, and the test that will guard the decision from now on
   - **Needs the owner:** what only the owner can decide

4. **Only the owner accepts or rejects.** When they do, set the status to Accepted or Rejected, with the date and their words. An ADR is never rewritten afterwards; a later decision supersedes it, and each links to the other.
5. **Root-level decisions.** If accepting it means changing the charter, the standing technology default or the cross-squad rule, quote the exact sentence that would change and add the proposed line to the charter's amendment log as **Proposed**. Do not edit the charter itself. A root-level change needs every function's sign-off (README.md Part 1).

```
ADR <NNNN>: <title>        Status: Proposed
Recommendation: <one line>
Charter change needed: none | <exact sentence>
Needs the owner: <decision>
```
