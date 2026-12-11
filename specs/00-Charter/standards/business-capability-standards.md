# Business Capability Standards

**TEMPLATE — fill in per README.md Part 4, §3. In this template repository, this file stays a template.**

Rules are numbered `BC-<n>`. Replace every `<placeholder>`.

## Capability inventory
(What the system does today, and what it's adding — enumerated at the
capability level, not the feature or screen level.)

### BC-1 The areas
| Area | ID prefix | Owning squad | Inventory |
|---|---|---|---|
| <Area name> | `<AREA>` | `<Squad>` | `specs/01-Business-Capabilities/business-capabilities.md` |

### BC-2 Every capability has an ID and a state
IDs are `<AREA>-<n>`, never reused. States: **Proposed**, **Approved**, **Building**, **Built**, **Retired**. Only the owner moves a capability from Proposed to Approved.

### BC-3 One door in
New capabilities enter only through `/new-capability`. Behaviour with no capability ID is undocumented scope, and a refusal at `/dod-check`.

## Domain rigor
(Standards this system's rules must align to, and where they
deliberately diverge and why.)

### BC-4 Domain sources
| Rule area | Source it aligns to | Deliberate divergence, and why |
|---|---|---|
| <e.g. calculations, terminology, regulated rules> | <standard, regulation, reference> | <none / ...> |

## Acceptance framing
(How a capability's requirement is written so it's directly buildable
and directly testable — not prose an engineer has to interpret.)

### BC-5 How acceptance is written
Each acceptance criterion is one line a test can check:

> **Given** <starting state>, **when** <action>, **then** <observable result>, **within** <limit, if any>.

Each criterion names the test that proves it once built. "Works well" or "is fast" is not a criterion.

## Owned by
Business/Product (or: the founder/lead, wearing this hat). Reviewed
every [cadence], and any time a real gap is found between documented
and actual behavior. Signed in the Definition of Done by `spec-reviewer` (signature 3).
