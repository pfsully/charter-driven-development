# Charter

**TEMPLATE — fill in per README.md Part 0, step 3, for a new project. In this template repository, this file stays a template.**

The charter is law. Claude reads it before writing any code, and nothing in a standards file, spec or prompt overrides it. Only the owner changes it, and every change goes in the amendment log below. Replace every `<placeholder>` and delete the guidance in parentheses once filled in.

## 1. Product vision and mission
(Two or three sentences, in the owner's own words from the intake: what the system is, who it is for, and the one thing it must do better than anything it replaces.)

**<System name>** is a <kind of system> for <primary users> that <core job>. It replaces <what users do today> with <what changes for them>.

## 2. Scope
- **In scope:** <the capability areas this system owns>
- **Out of scope, on purpose:** <things it will deliberately never do, and why — deferring is a decision, not an oversight>
- **Platforms and environments:** <web / mobile / desktop / service; supported versions; where it runs>

## 3. Module boundaries and dependency direction
(Full tier. The units the code is split into, what each owns, and which way dependencies may point. These boundaries become the squads' paths — see `docs/Parallel-Squad-Worktree-Orchestration.md`.)

1. **`<module-a>`** (<one-line role>)
   - **Owns:** <responsibilities>
   - **May depend on:** <nothing / modules>
   - **Must never:** <the thing this module is most tempted to do and must not>
2. **`<module-b>`** (<one-line role>)
   - **Owns:** <responsibilities>
   - **May depend on:** `<module-a>`
   - **Must never:** <...>

Dependencies point one way only, <down / inward>. Cycles are forbidden.

## 4. Shared contracts
(The things more than one squad depends on. A change to any of them is Tier 3: an ADR and the owner's approval before code, and it is built alone, never in parallel.)

1. `<shared-contract>`: <what it is, e.g. the canonical data model, a public interface, a persistent file format, the build configuration>
2. `<shared-contract>`: <...>

## 5. Non-negotiables
(The short list of absolute rules that don't get re-litigated per capability. Derived from the owner's intake — see README.md Part 0, step 1 — not invented to fill space. Each one should be checkable: a reviewer must be able to point at a line of code that keeps or breaks it. If something is genuinely unresolved rather than fixed, list it under Open questions, not as an assumed answer.)

Example shapes, to replace:
- "Exactly one <component> owns <responsibility>; nothing else may <do it>."
- "<Data class> never leaves <boundary> except by <the user's explicit action>."
- "Every <state change> goes through <one shared layer>; no direct writes."
- "The system keeps working <offline / degraded> for <these capabilities>."

1. [ ]
2. [ ]
3. [ ]

## 6. Never
(The short list of actions Claude must never take in this repository, in any tier of work. Copied into CLAUDE.md so it is read every session.)

1. [ ] <e.g. weaken, skip or loosen a test to make it pass>
2. [ ] <e.g. build a screen whose wireframe the owner hasn't approved>
3. [ ] <e.g. merge into the default branch, force-push, or open a pull request unless the owner asks>
4. [ ] <e.g. hand-edit a generated file>

## 7. Open questions
| # | Question | Raised | Needed by |
|---|---|---|---|
| | | | |

## 8. Order of authority
When documents disagree: the owner's newest recorded decision, then this charter, then the phase build guides, then the standards files, then everything else.

## Amendment log
(Every change to this file, the standing technology default, or the cross-squad change-control rule — one line each: date, what changed, why, who signed off. Never edit the non-negotiables above without adding a line here.)

| Date | Change | Rationale | Signed off by |
|---|---|---|---|
| | | | |
