---
description: Add a capability to the inventory, with its spec, ready for the owner to approve
argument-hint: "<what a user should be able to do>"
---
New capability: $ARGUMENTS

This is the one door every new capability comes through. It writes specs, never code. See README.md Part 0, steps 4-7.

1. **Say it as the user would.** One sentence: "As <persona>, I can <do something>." If the sentence needs "and", it may be two capabilities; ask before treating it as one.
2. **Look for it first.** Search `specs/01-Business-Capabilities/business-capabilities.md`, every gap log, and the code. If it already exists, or is partly built, say where, and stop.
3. **Test it against strategy.** Using `strategy-standards.md`: whose need does it serve, does it fit what the product is for, does it break anything the strategy says the product must never do? If it fails one, say which rule, and ask before going on.
4. **Place it.**
   - the business area, and the next free ID in that area (for example `<AREA>-<n>`);
   - the owning squad, or a proposal for a new squad (README.md Part 2);
   - whether it changes a shared contract (if so, it is Tier 3 and needs `/adr` before anything else);
   - the class of each piece of data it touches, from `security-standards.md`;
   - any running cost (`infra-ops-standards.md`).
5. **Write the specs.**
   - a row in `business-capabilities.md`, state **Proposed**;
   - a row in the owning squad's capability spec;
   - unless it is a single setting, a feature spec at `specs/07-Feature-Specs/<short-name>.md` with: what it does, what it explicitly does not do, acceptance criteria written to `business-capability-standards.md` (each one testable, each with its limit), the data it touches and their classes, and open questions;
   - if it has a screen, a wireframe in `specs/03-User-Experience/wireframes/` with every part `ux-standards.md` requires, marked **Draft**. If the question is how it feels, moves, sounds or flows, offer `/playable-sample`;
   - a row in the squad's gap log: "not yet built";
   - if it needs an architecture decision, run `/adr`.
6. **Stop.** Write no application code. Finish with a short summary, the files written, and the questions only the owner can answer, including approval of the spec and of any wireframe.

```
NEW CAPABILITY: <ID> <name>        State: Proposed
Squad: <Squad>     Tier: 2 | 3     Shared contract: none | <which>
Files written: <list>
Needs the owner: <approvals and questions>
```
