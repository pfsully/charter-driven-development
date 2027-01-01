---
description: Check that the work in hand has the charter cover and the specs it needs, before any code is written
argument-hint: "[capability ID, screen, or description; default: the current branch's changes]"
---
Check the specs for: $ARGUMENTS

Read, decide, report. Change nothing. This command is the gate `/build-capability` runs first; it can also be run on its own at any time.

If nothing is named, use the current branch's changes:
`git diff --stat $(git merge-base HEAD @{upstream} 2>/dev/null || echo HEAD~1)` and `git status --short`.

**Lite tier:** steps 1, 2, 5 and 8 are enough, and there is one shared gap log instead of one per squad. Full tier runs every step.

1. **Capability.** Find its ID in `specs/01-Business-Capabilities/business-capabilities.md`. If it has none, stop and suggest `/new-capability`. Never invent an ID to get past this step.
2. **Charter.** Read `specs/00-Charter/charter.md`, and the phase build guide that covers this work if there is one. Quote the non-negotiable or clause that allows the work, and any that limits it. If no clause covers it, say so: that is a Tier 3 question (see `docs/Intent-Auto-Routing-Protocol.md`), not something to assume.
3. **Squad.** Name the owning squad. Read its `specs/Build-Procedure-<Squad>.md`, its capability spec and its gap log. Is there already a gap row for this? Does every path the work will touch sit inside that squad's paths? If not, it is a cross-squad change: name the other squad and the spec that would authorize crossing (README.md Part 2, "The cross-squad rule").
4. **Screens.** If a screen is added or gains a region, find its wireframe in `specs/03-User-Experience/`. It must have every required part listed in `ux-standards.md` (regions, data bindings, states, actions, open questions) and be marked **Approved** by the owner. A draft does not count. If a working prototype was approved for it, the wireframe names the prototype's number and matches it, and every stand-in has its real replacement in the spec. An approved prototype with an unapproved wireframe is NOT READY.
5. **Data.** Give each new piece of stored, sent or logged data its class from `security-standards.md`. Data with no class is a finding, not a default.
6. **Shared contracts.** Say whether the work touches a shared contract, as listed in CLAUDE.md and `docs/Parallel-Squad-Worktree-Orchestration.md`. If it does, it cannot run in parallel with other squads, and it probably needs `/adr` first.
7. **Cost.** Does anything add a running cost, a new service, or a new third-party dependency (`infra-ops-standards.md`)?
8. **Proof.** Name the test that will prove the capability, with its limit or threshold from `qa-verification-standards.md`.
9. **Model.** If a trained or fine-tuned model is in scope, confirm `ai-model-standards.md` is filled in for it.

Finish with exactly this block:

```
SPEC CHECK: READY | NOT READY
Capability: <ID and name>     Squad: <Squad>     Tier: 1 | 2 | 3
Parallel-safe: yes | no, because <reason>
Charter cover: <quoted clause, with file>
Missing: <each missing thing, and the file it belongs in>, or "nothing"
Needs the owner: <each decision only the owner can make>, or "nothing"
```

READY means every line above is satisfied by a file that exists today, not by one you plan to write.
