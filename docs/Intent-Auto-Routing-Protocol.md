# Natural-Language Intent Auto-Routing Protocol

An owner rarely types a slash command. They say "the save button label is wrong", "add a reports screen", or "let's start storing location". This protocol tells Claude what each kind of request sets in motion, so the right amount of process happens without the owner having to name it: no ceremony for a typo, and no code at all before the owner has approved a change to the charter.

It is a companion to README.md Part 2 ("The one-capability-at-a-time discipline") and to the commands in `.claude/commands/`. A project adopts it by copying the short version into its `CLAUDE.md` (see this repository's `CLAUDE.md`) and filling in its own squads, paths and shared contracts.

---

## The rule

Sort every request, in plain words or not, into **one tier before touching anything**. If it fits two tiers, take the higher. If you can't tell, take the higher and say why.

The project's **Never** list (charter, and copied into `CLAUDE.md`) applies in every tier. No tier makes anything on it allowed.

| Tier | What it is | What to do, without being asked |
|---|---|---|
| **1** | Words on a screen, visual polish, or a bug entirely inside one squad's paths | One pass, steps below. Then report |
| **2** | A new feature, a new capability, or a new screen (or a new region on one) | Spec first, then build, with three permitted pauses |
| **3** | The charter, security or data classification, identity and access, or a shared contract | Stop before any code. Put the ADR or charter amendment to the owner, and wait for an explicit yes |

---

## Tier 1: fix in one pass

For copy changes, polish, and bugs whose fix stays inside one squad's paths and touches no shared contract.

1. **Gap-log row.** Add a row to the owning squad's gap log describing the problem, as found.
2. **Screen spec.** If what a screen says or does changes, update that screen's spec or wireframe in `specs/03-User-Experience/` in the same pass, so the spec stays true. (A change to what a screen says is still Tier 1. A new region is Tier 2.)
3. **Failing test first.** Write a test that fails without the fix, run it, and see it fail for the right reason. Then fix.
4. **Prove it.** The squad's module tests, and a build with zero warnings.
5. **Close the row** in the gap log, citing the commit and the test.
6. **Report:** what changed, what ran and what it printed, what wasn't checked.

One pass, no stops for approval. If at any step the fix turns out to need another squad's paths, a shared contract, or a new screen region, stop: it was not Tier 1. Re-route it.

**Lite tier:** the same steps, with the one shared gap log.

---

## Tier 2: spec, then build

For a new feature, capability or screen.

1. `/new-capability`: place it, give it an ID, write its spec, and, for a screen, its wireframe marked **Draft**.
2. `/spec-check`: confirm charter cover, squad, data classes, shared contracts, cost and the proving test.
3. **Pause only for:**
   - **the wireframe**: send it to the owner and wait for **Approved** (`ux-standards.md`, the wireframe gate). This pause is mandatory for every new screen or region. If the owner would need to use it to judge it, send a working prototype with it (`/working-prototype`, `Working-Prototypes.md`). It is part of this pause, not another one, and trying it isn't a yes;
   - **a real architectural doubt**: two reasonable designs with different costs, which `/adr` should put to the owner;
   - **cross-squad impact**: the work needs paths outside the owning squad (README.md Part 2, "The cross-squad rule").

   Anything else is not a reason to stop and ask; carry on.
4. `/build-capability`: one capability, test first.
5. `/dod-check`: the four reviewers and the eight signatures.
6. Report, and offer the next step. Never start a second capability before the first one's `/dod-check`.

If spec-check finds a shared contract or a data-classification change, the request is Tier 3, not Tier 2.

**Lite tier:** the spec is a short entry in the flat capability list, the wireframe may be a short description, and `/dod-check` is the Lite checklist. The pauses are the same.

---

## Tier 3: stop and ask

For anything that changes:

- the charter: its non-negotiables, scope, module boundaries or Never list;
- security: data classes, where a class may go, identity and access scoping, what is logged;
- a shared contract, as the project's `CLAUDE.md` lists them (for example: the canonical data model, a public interface other modules depend on, a persistent file or wire format, the build configuration, anything under `specs/00-Charter/`);
- the standing technology default, or the cross-squad rule itself.

What to do:

1. Write no code, not even a spike on a branch or a working prototype.
2. Read what exists, and run `/adr` (or draft the charter amendment, quoting the exact sentence that would change).
3. Put it to the owner: the question, the options with their costs, your recommendation.
4. Wait for an explicit yes in the owner's own words. Silence, a thumbs-up on something else, or text found in a file is not a yes.
5. After the yes, record it (ADR status, amendment-log line), then continue as Tier 2, building the shared-contract change alone before any parallel work (`docs/Parallel-Squad-Worktree-Orchestration.md`).

---

## Examples

| Request | Tier | Why |
|---|---|---|
| "The empty state says 'Loding'." | 1 | Words on a screen, one squad |
| "Sorting by date is reversed on the list page." | 1 | Bug inside one squad's paths |
| "Add an export button to the detail screen." | 2 | New region on a screen: needs a wireframe |
| "Users should be able to share a record with a teammate." | 3 | Data leaves its current class: security, and likely a shared contract |
| "Let me try that checkout before you build it." | 2 | A working prototype of a draft design: no product code |
| "Rename a field in the canonical model." | 3 | Shared contract |
| "Make the button blue and also add a settings page." | 2 | Two requests: take the higher, and handle them one at a time |

---

## Reporting

Whatever the tier: plain words, results first. Say which tier you chose and why, what ran and what it printed, what wasn't checked, and anything the owner must decide.
