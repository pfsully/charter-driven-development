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
- [ ] AI/ML model governance (if a trained or fine-tuned model is in
      scope): model inventoried, risk tier assigned, and every
      applicable section of ai-model-standards.md complete
- [ ] Verification: required evidence attached per
      qa-verification-standards.md
- [ ] Testing personas: the suites of every persona this change touches
      pass, and the launch-gate persona's suite passes on real target
      hardware before a release (testing-personas.md)
- [ ] Engineering: follows required patterns and non-functional
      requirements (dev-standards.md)
- [ ] The gap log reflects the current, real state — not the intended
      state
- [ ] Squad boundary: every path touched belongs to this change's own
      squad, or paths outside it were proposed and confirmed first
