---
description: Run the four reviewer agents at once and assemble the eight-signature Definition of Done
argument-hint: "[what is being signed off; default: the current branch]"
---
Sign off: $ARGUMENTS

Walk `specs/06-Definition-of-Done/definition-of-done.md` for the capability just built. Nothing is checked off on an assertion: every signature needs a concrete piece of evidence, or it stays open. The reviewers start fresh, so the reasoning pass that built the work never certifies it (README.md Part 1).

**Lite tier:** with no reviewer agents installed, walk the short Lite checklist yourself in a fresh pass, item by item, with the same evidence rules. Everything below is the Full tier.

1. **Scope.** Identify what is being signed off: the branch, its base (the phase branch it was cut from, not the default branch), the head commit, `git diff --stat <base>...HEAD` and `git status --short`. If it is not clear which capability is under review, stop and ask. Read the Definition of Done.

2. **Start all four reviewers in one message**, as four Agent calls, so they run at the same time:

   | Agent | Signs |
   |---|---|
   | `architecture-reviewer` | 1 Enterprise Architecture & Governance, 6 Development/Engineering |
   | `spec-reviewer` | 2 Strategy & Executive Intent, 3 Business/Product, 4 UX |
   | `privacy-auditor` | 5 Security, 8 Infrastructure & Cloud Operations |
   | `qa-verifier` | 7 QA/Verification |

   If a trained or fine-tuned model is in scope, `architecture-reviewer` and `privacy-auditor` also each review their half of `ai-model-standards.md`; that is a specialization of signatures 1 and 5, not a ninth.

   Give each one the base, the head commit, the capability ID, and the list of changed files. Do not use worktree isolation for reviewers: they must see uncommitted work, and none of them may edit. While they run, do not start builds or tests yourself: `qa-verifier` is using the machine.

3. **Wait for all four.** Never predict or fill in a reviewer's result. When they return, check the evidence behind every REFUSED yourself, and spot-check at least one SIGNED item from each reviewer against the files. A reviewer that could not run something signs NOT CHECKED, and NOT CHECKED is not a pass.

4. **Optional: cross-model verification.** If `scripts/cross-model-verify.sh` exists and `OPENAI_API_KEY` is set (test with `[ -n "$OPENAI_API_KEY" ]`; never print the key), offer to run:

   ```
   scripts/cross-model-verify.sh <path-to-diff> specs/06-Definition-of-Done/definition-of-done.md "<capability name>"
   ```

   It reinforces the independent review; it never replaces any signature. If it is missing, unconfigured, fails or times out, say it was skipped and why, and carry on. See `docs/Cross-Model-Verification.md`.

5. **Assemble the sheet**, one line of evidence per signature:

   ```
   DEFINITION OF DONE: <capability or phase>          commit <hash>, <date>
   1 Enterprise Architecture   SIGNED | REFUSED | NOT CHECKED   <evidence>
   2 Strategy                  ...
   3 Business/Product          ...
   4 UX                        ... (or "no screen changed")
   5 Security                  ...
   6 Development               ...
   7 QA/Verification           ...
   8 Infrastructure & Ops      ...
   AI/ML model governance      n/a | SIGNED | REFUSED | NOT CHECKED
   Cross-model check           not run | PASS | FAIL (additional, not a signature)
   Gap log true      yes | no
   Squad boundary    kept | crossed, agreed in <where>
   RESULT: DONE | NOT DONE, because <reason>
   Not checked: <everything no reviewer could verify>
   Needs the owner: <decisions>
   ```

   The result is **DONE** only with all eight signed, the gap log true today, and the squad boundary kept or its crossing agreed in writing.

6. **Record it.** Append the sheet to the Definition of Done history (or wherever this build records it). For each item refused or not checked that has no gap ID yet, name the gap log it belongs in and the row to add; add the rows once the owner agrees. An unchecked item with no gap row is worse than an honestly open one.

7. **Fix nothing in this command.** Offer to fix what was refused, each fix as its own pass followed by another `/dod-check`.
