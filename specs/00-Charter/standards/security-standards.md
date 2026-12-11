# Security Standards

**TEMPLATE — fill in per README.md Part 4, §5. In this template repository, this file stays a template.**

Rules are numbered `SE-<n>`. Replace every `<placeholder>`. Any change to data classification, identity or access scoping is Tier 3 (`docs/Intent-Auto-Routing-Protocol.md`): an ADR or charter amendment, and the owner's approval, before code.

## Data classification
(Every category of data this system touches, and exactly what's
allowed to happen to each category — required for any system handling
personal, health, or financial data. See README.md Part 3.3's A/B/C/D
pattern for a starting scheme.)

### SE-1 Data classes
| Class | What | Where it may go | Where it must never go |
|---|---|---|---|
| **A** <e.g. Private> | <data items> | <e.g. this device; the user's own private store> | <e.g. any server operated by us> |
| **B** <e.g. Device-direct> | <data items> | <e.g. straight to the named vendor> | <e.g. through or into our backend> |
| **C** <e.g. Reference> | <data items> | <e.g. ephemeral round-trip, nothing kept> | <e.g. logs, analytics> |
| **D** <e.g. Released by the user> | <data items> | <only by the user's explicit action, to a destination they choose> | <anywhere automatic> |

New data gets a class before it is stored, sent or logged. Moving data to a less protected class needs <the user's action each time / an ADR>.

### SE-2 Where today's code stands
(Known places where the code does not yet meet SE-1, each with its gap-log ID. Honest, not aspirational.)

## Identity and access
(Auth mechanism — accounts, device attestation, or both — and exactly
what each role/device is scoped to see or do.)

### SE-3 Who is who
| Role / device | Authenticated by | May see | May do |
|---|---|---|---|
| <role> | <mechanism> | <data classes / scopes> | <actions> |

Every check is enforced where the data lives, never only hidden in the interface.

### SE-4 Secrets
Secrets live in <secret store>, never in the repository, fixtures, logs or prompts.

### SE-5 Input from outside
Files, uploads and responses from outside are size-bounded, type-checked and integrity-verified where <condition>. Failure is handled, never assumed away.

### SE-6 Third parties
Each new vendor, SDK or service has recorded due diligence (<what is checked>) before it is added.

## Audit and logging requirements
(What has to be logged, in what format, for how long — and, just as
important for a privacy-sensitive system, what must never be logged.)

### SE-7 Logging
- **Must be logged:** <events>, in <format>, kept for <period>.
- **Must never be logged:** <class A data, credentials, tokens, ...>.

## Framework mapping
(How these controls map to the external frameworks this system is
actually held to. See the companion `docs/Regulatory-Assessment.md`
for the standing mapping this process carries forward, and update it
here with the system-specific citation — not a restatement of that
document.)

### SE-8 What it's held to
| Control (`SE-<n>`) | Framework | Clause |
|---|---|---|
| | | |

## Owned by
Security (or: the founder/lead, wearing this hat). Reviewed every
[cadence]. Any change to data classification, identity, or access
scoping requires this signature before merge, no exceptions. Signed in the Definition of Done by `privacy-auditor` (signature 5).
