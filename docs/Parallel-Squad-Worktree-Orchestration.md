# Parallel Squad Worktree Orchestration Protocol

Simulated squads (README.md Part 2) let one person work as several teams. With Claude Code's subagents and git worktrees, the squads can also work at the same time: one subagent per squad, each in its own isolated checkout. This protocol says when that is allowed, how to start and brief the subagents, and how the work comes back together without breaking a shared contract.

It is a Full-tier practice. A Lite build has no squads, and builds one thing at a time.

A project adopts it by copying the short version into its `CLAUDE.md` (see this repository's `CLAUDE.md`) and filling in the squad table and shared-contract list below with its own paths.

---

## Authority

The owner authorizes Claude Code to start subagents without asking, in the two cases below and within these rules. Nothing here widens what a subagent may do: the project's **Never** list applies to each subagent, and so do the session's permissions.

## Squads and their paths

Each squad writes only inside its own paths. Fill in per project:

| Squad | Writes only in |
|---|---|
| `<Squad-A>` | `src/<area-a>/`, `tests/<area-a>/` |
| `<Squad-B>` | `src/<area-b>/`, `tests/<area-b>/` |
| `<Squad-C>` | `src/<area-c>/` except `<subfolder>/`, `tests/<area-c>/` |

Paths must not overlap. If two squads need the same folder, the folder is a shared contract or the split is wrong.

---

## Case 1: building in parallel

Give each squad its own subagent, with worktree isolation (`isolation: "worktree"` on the Agent call), **only when all of these hold**:

- each task has an **approved spec** (and, for a screen, an approved wireframe);
- each task stays inside **one squad's paths**;
- **no task needs another's result**;
- **no task changes a shared contract** (below).

If any one fails, build in order, one at a time.

**Start them in one message, at most four at a time.** Each brief names:

- the capability ID;
- the squad's paths, and that nothing outside them may be written;
- the spec (and wireframe) to build against;
- the tests to write first;
- the base commit hash, and the branch to create from it;
- "commit to your own branch; don't push or merge".

A brief is the only context a subagent has: make it complete enough that it never needs to guess.

## Shared contracts: build one at a time, in this order

Anything that touches a **shared contract** is done alone, finished and tested, before any squad starts. Fill in per project, in dependency order:

1. `<shared-contract>`: the lowest layer (for example the core module's public types, the canonical data model, a persistent format)
2. `<build-config>`: the package manifest, build configuration, or generated-project source
3. a public type of a module that another module in this round depends on
4. shared app scaffolding, and anything under `specs/00-Charter/`

If a squad finds mid-task that it needs one of these, it **stops and reports**. It does not make the change. The orchestrating session then handles that change on its own (Tier 3 if it is a contract change: see `docs/Intent-Auto-Routing-Protocol.md`), commits it, and restarts the squads from the new hash.

## One machine

- **Commit shared work first.** Commit everything the squads need before starting them, and give each brief that commit's hash. A new worktree may start from an older branch, so a squad's first step is `git switch -c squad/<squad>-<capability> <hash>`.
- **Files git doesn't hold.** A new worktree lacks anything ignored by git (large assets, local config, fetched dependencies). The brief says how to get them: a fetch script, or copying from the main folder.
- **Separate build folders.** Each subagent builds into its own output, cache or derived-data directory, so parallel builds don't collide.
- **Module tests only.** Each subagent runs only its own module's tests. Full suites, and anything needing exclusive resources (devices, simulators, ports, the screen), run once, at the end, by one agent alone.

## Coming back together

The session that started the squads:

1. Reviews each squad's diff against its spec and its paths. A write outside the squad's paths is rejected, not merged.
2. Merges the branches into its own feature branch **one at a time, in dependency order**: the lowest module first, then downward in the module order the charter sets.
3. Runs the targeted tests **after each merge** (the full suite when shared code changed; [Release Testing](Release-Testing.md) §7), then one full run on the merged result, and stops at the first failure. Only the merge stops: one squad chases it, the others continue from the last green commit ([Keeping Work Moving](Keeping-Work-Moving.md) §1–2).
4. **A conflict in a shared contract means the split was wrong.** Stop merging, and do the rest in order, one at a time.
5. Runs the end-of-round suites (the ones too heavy for parallel runs), then `/dod-check` for each capability.

Never push, merge into the default branch, or open a pull request unless the owner asks.

---

## Case 2: reviewing in parallel

`/dod-check` starts `spec-reviewer`, `architecture-reviewer`, `privacy-auditor` and `qa-verifier` in **one message**. They work in the main folder, not in worktrees, because a worktree would not contain uncommitted changes. **None of them may edit.** Only `qa-verifier` builds or runs tests; the other three read. Between them they give the eight signatures of the Definition of Done:

| Agent | Signs |
|---|---|
| `architecture-reviewer` | 1 Enterprise Architecture & Governance, 6 Development/Engineering |
| `spec-reviewer` | 2 Strategy & Executive Intent, 3 Business/Product, 4 UX |
| `privacy-auditor` | 5 Security, 8 Infrastructure & Cloud Operations |
| `qa-verifier` | 7 QA/Verification |

While they run, the orchestrating session starts no builds or tests of its own: `qa-verifier` has the machine.

---

## Checklist before starting squads

- [ ] Every task has an approved spec (and wireframe, if a screen)
- [ ] Every task stays inside one squad's paths
- [ ] No task depends on another's result
- [ ] No task changes a shared contract, or that change is already built, tested and committed
- [ ] Shared work committed; hash in every brief
- [ ] At most four subagents
- [ ] Each brief says how to fetch files git doesn't hold, and which build folder to use
