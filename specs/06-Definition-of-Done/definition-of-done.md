# Definition of Done

**TEMPLATE — this is the Full-tier version per README.md Part 4, item 6. For Lite tier, use a short checklist instead (README.md, Adoption Tiers table).**

Before any change is considered complete, confirm:

- [ ] Architecture: conforms to canonical data models and integration
      contracts (ea-standards.md)
- [ ] Security: required controls verified and logged, data
      classification respected, mapped to the applicable framework
      (security-standards.md)
- [ ] Business: matches the documented capability exactly, no
      undocumented behavior introduced (business-capability-standards.md)
- [ ] UX (if real screens exist): matches persona/journey/resilience
      requirements (ux-standards.md)
- [ ] Working prototype (if one was approved): the build does what the yes
      covered, every stand-in was replaced or has a gap row, none of the
      prototype's code is in the product, and the prototype is marked
      superseded (docs/Working-Prototypes.md §7)
- [ ] AI/ML model governance (if a trained or fine-tuned model is in
      scope): model inventoried, risk tier assigned, and every
      applicable section of ai-model-standards.md complete
- [ ] Verification: required evidence attached per
      qa-verification-standards.md
- [ ] Testing personas: the suites of every persona this change touches
      pass, and the launch-gate persona's suite passes on real target
      hardware before a release (testing-personas.md)
- [ ] Release (only when this change ships to users): the production
      sign-off is complete, with no failing test and no critical finding
      (docs/Release-Testing.md §5)
- [ ] Engineering: follows required patterns and non-functional
      requirements (dev-standards.md)
- [ ] The gap log reflects the current, real state — not the intended
      state
- [ ] Squad boundary: every path touched belongs to this change's own
      squad, or paths outside it were proposed and confirmed first

## Who signs (Full tier)

`/dod-check` starts four reviewer agents in one message. Between them they give the eight signatures; none of them wrote the change, and none of them edits.

| # | Function | Reviewer |
|---|---|---|
| 1 | Enterprise Architecture & Governance | `architecture-reviewer` |
| 2 | Strategy & Executive Intent | `spec-reviewer` |
| 3 | Business/Product | `spec-reviewer` |
| 4 | UX | `spec-reviewer` |
| 5 | Security | `privacy-auditor` |
| 6 | Development/Engineering | `architecture-reviewer` |
| 7 | QA/Verification | `qa-verifier` (the only one that builds and runs tests) |
| 8 | Infrastructure & Cloud Operations | `privacy-auditor` |

AI/ML model governance, when in scope, is reviewed by `architecture-reviewer` and `privacy-auditor` together. The gap-log and squad-boundary lines are checked by `spec-reviewer` and confirmed by whoever runs `/dod-check`.

Each signature is **SIGNED**, **REFUSED** or **NOT CHECKED**, with one line of evidence. NOT CHECKED is honest, and it is not a pass. A signature belongs to one commit: a later commit that changes code needs it again.
