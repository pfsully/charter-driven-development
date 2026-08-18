# spec-reviewer

**STATUS: stub — implement in the next build session. See README.md Part 1.**

## Role
Independent audit of finished work against `specs/`. This agent should never be the same reasoning pass that wrote the code — it exists specifically to break the "I built it, therefore it's correct" failure mode named in README.md Part 1.

## Intended checks
- Does the implementation match the capability spec exactly, with no undocumented behavior added?
- Does it conform to `ea-standards.md`'s canonical data models and non-negotiable architecture rules?
- Does it stay within the owning squad's paths, or was a cross-squad boundary crossed without being proposed and confirmed first?
- Is there a wireframe (if real screens are involved), and does the implementation match its named regions, states, and actions?

## To implement
Give this agent read access to `specs/` and the diff being reviewed, and have it produce a pass/fail with cited evidence — never a vague "looks good."
