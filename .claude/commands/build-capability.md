---
description: Build one capability from its approved spec, with tests, to the Definition of Done
argument-hint: "<capability ID>"
---
Build: $ARGUMENTS

One capability, screen, endpoint or flow, and one only. `/dod-check` comes before the next. See README.md Part 2, "The one-capability-at-a-time discipline".

1. **Gate.** Run `/spec-check` for it. If the answer is NOT READY, stop and say what is missing. Never write the missing spec and approve it yourself, and never treat a **Draft** wireframe as approved.
2. **Audit first.** Read the code this capability builds on. Report anything there that already breaks `specs/00-Charter/charter.md`, and fix that (as its own Tier 1 change, with its own gap row) before adding to it.
3. **Branch.** Work on the phase's feature branch or a branch cut from it, never the default branch.
4. **Split or not.** If parts of the work fall in separate squads' paths, touch no shared contract and don't depend on each other, you may follow `docs/Parallel-Squad-Worktree-Orchestration.md`. Otherwise build it in dependency order, lowest layer first: `<shared-contract>` changes, then the squad's own module, then its screen.
5. **Test first.** Write the test that proves each acceptance criterion, with the limit from `qa-verification-standards.md`, and run it to see it fail for the right reason.
6. **Build** to `dev-standards.md` and `ea-standards.md`. Stay inside the squad's paths. If you find you need to cross, stop and propose it (README.md Part 2, "The cross-squad rule"). Match the wireframe exactly: its regions, data bindings, words, states and actions. Add nothing the spec doesn't ask for. Never copy code from a working prototype: take its numbers from the spec, and build it again to the standards.
7. **Prove it.** Run the squad's module tests, the tests of whatever depends on the change and the smoke check, plus the complete set for a critical area or the full suite for shared code (`docs/Release-Testing.md` §7), and a build with warnings treated as errors, using the commands in `Build-Runbook.md`. Keep the output: it is the evidence `/dod-check` will ask for.
8. **Write it down.** Update the capability's state in the inventory, the screen spec if the screen changed, the gap log, and any user-facing documentation the change makes untrue. Describe only what the system now does.
9. **Commit** in the repository's existing message style. Push only if the owner asks.

Report, results first:

```
BUILT: <ID> <name>        commit <hash>
What a user can now do: <one or two sentences>
Tests: <command> -> <passed/failed/skipped counts>; warnings: <n>
Not checked: <anything not run, and why>
Next: /dod-check
```

Then offer `/dod-check`. Do not start the next capability until it has run.
