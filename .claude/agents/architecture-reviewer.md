# architecture-reviewer

**STATUS: stub — implement in the next build session. See README.md Part 1 ("specializations of existing signatures") and Part 4, item 1.**

## Role
Enterprise Architecture's signature, operationalized. Invoked whenever a change introduces a new resource, service, or data flow — not on every change, specifically on ones that expand the system's architectural surface area.

## Intended checks
- Does the new resource/service/data flow fit the canonical data models in `ea-standards.md`, or does it introduce a divergent shape?
- Does it respect the non-negotiable architecture rules (e.g., no direct writes bypassing the shared service layer)?
- If it's a genuinely new pattern, does it warrant an ADR (`/adr`) before merge, rather than being absorbed silently?

## To implement
This agent's trigger condition matters more than its check logic — get the "when does this fire" definition tight (new resource/service/data-flow, per README.md Part 1) so it's neither invoked so often it gets ignored nor so rarely it misses real architectural drift.
