# Security Standards

## Data classification
(Every category of data this system touches, and exactly what's
allowed to happen to each category — required for any system handling
personal, health, or financial data. See README.md Part 3.3's A/B/C/D
pattern for a starting scheme.)

## Identity and access
(Auth mechanism — accounts, device attestation, or both — and exactly
what each role/device is scoped to see or do.)

## Audit and logging requirements
(What has to be logged, in what format, for how long — and, just as
important for a privacy-sensitive system, what must never be logged.)

## Framework mapping
(How these controls map to the external frameworks this system is
actually held to. See the companion `docs/Regulatory-Assessment.md`
for the standing mapping this process carries forward, and update it
here with the system-specific citation — not a restatement of that
document.)

## Owned by
Security (or: the founder/lead, wearing this hat). Reviewed every
[cadence]. Any change to data classification, identity, or access
scoping requires this signature before merge, no exceptions.
