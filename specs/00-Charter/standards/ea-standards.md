# Enterprise Architecture Standards

**TEMPLATE — fill in per README.md Part 4, §1. In this template repository, this file stays a template.**

Rules in this file are numbered `EA-<n>` so specs, reviews and commit messages can cite them. Write each rule so a reviewer can point at a line of code that keeps or breaks it. Replace every `<placeholder>`.

## Canonical data models
(The one shared shape for each core concept in this system — not a
different shape per squad or per screen.)

| Concept | Canonical type / schema | Owned by | Lives in |
|---|---|---|---|
| `<Concept>` | `<TypeName>` / `<schema file>` | `<Squad>` | `src/<area>/` |

### EA-1 One shape per concept
Every squad reads and writes `<Concept>` through `<TypeName>`. A new field is added to the canonical type, never to a squad-local copy.

## Integration contracts
(How internal components and external services talk to each other —
required interfaces, versioning, deprecation policy.)

### EA-2 <Interface> is the only way in
`<module-a>` is reached only through `<interface>`. Versioning: <scheme>. Deprecation: <notice period, and how>.

### EA-3 Persistent formats evolve safely
New fields in `<format>` are optional or defaulted. A version change ships with a migration and a test that reads the previous version.

## Non-negotiable architecture rules
(e.g., "no direct writes from a route/view — every write goes through
one shared service/transition layer.")

### EA-4 Dependencies point one way
`<module-b>` may depend on `<module-a>`; never the reverse. Enforced by `<test or tool>`.

### EA-5 Exactly one <component>
Exactly one `<component>` exists at runtime, owned by `<module-a>`. Everything else attaches to it.

### EA-6 Shared contracts change alone
A change to anything listed in the charter's "Shared contracts" needs an accepted ADR (`/adr`) and is built on its own, never in parallel with other squads.

### EA-7 Decisions are written down
Every architecture decision is an ADR in `specs/02-Product-Architecture/adr/`, recorded when it is made.

## Owned by
Enterprise Architecture & Governance (or: the founder/lead, wearing
this hat). Governs the other seven. Reviewed every [cadence].
Amendments require this function's sign-off plus notice to the other
seven. Signed in the Definition of Done by `architecture-reviewer` (signature 1).
