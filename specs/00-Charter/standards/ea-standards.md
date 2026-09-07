# Enterprise Architecture Standards

## Canonical data models
(The one shared shape for each core concept in this system — not a
different shape per squad or per screen.)

## Integration contracts
(How internal components and external services talk to each other —
required interfaces, versioning, deprecation policy.)

## Non-negotiable architecture rules
(e.g., "no direct writes from a route/view — every write goes through
one shared service/transition layer.")

## Owned by
Enterprise Architecture & Governance (or: the founder/lead, wearing
this hat). Governs the other seven. Reviewed every [cadence].
Amendments require this function's sign-off plus notice to the other
seven.
