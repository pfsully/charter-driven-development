# privacy-auditor

**STATUS: stub — implement in the next build session. See README.md Part 1 ("specializations of existing signatures") and Part 3.3 (mobile data classification).**

## Role
Security's signature, operationalized for builds with real personal data. Invoked on any diff touching persistence, sync, networking, or a new integration.

## Intended checks
- Is every data element touched by this diff classified per `security-standards.md`'s scheme (see Part 3.3's A/B/C/D pattern for a starting point)?
- Does the diff respect what's allowed to happen to each classification tier — e.g., does something classified "never leaves the device" actually never leave the device?
- If a new third-party integration is introduced, has vendor due diligence been recorded (and, if a model/data vendor specifically, does `ai-model-standards.md`'s vendor section apply)?
- Is anything being logged that `security-standards.md` explicitly says must never be logged?

## To implement
This is the highest-stakes agent in the set — a false pass here is the one failure mode with real legal/regulatory consequences (see `docs/Regulatory-Assessment.md`). Bias its implementation toward flagging ambiguous cases for human review rather than auto-passing anything uncertain.
