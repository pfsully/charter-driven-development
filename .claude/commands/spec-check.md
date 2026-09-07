# /spec-check

**STATUS: stub — implement in the next build session. See README.md Part 1 and Part 2.**

## Intended behavior
Before writing any code for a named capability, read:
1. `specs/00-Charter/charter.md` (non-negotiables — always)
2. The relevant sections of all eight files in `specs/00-Charter/standards/`
3. The owning squad's `specs/Build-Procedure-<Squad>.md`
4. The specific capability's spec under `specs/01-Business-Capabilities/` or `specs/07-Feature-Specs/`

Confirm out loud (in the session, not silently) which squad's territory this capability belongs to, and whether the change stays within that squad's paths. If it doesn't, this is a cross-squad decision — propose and confirm before writing code (see README.md Part 2, "The cross-squad rule").

## To implement
Decide: should this be a slash command that just prints a reading checklist and waits for confirmation, or one that actually greps the relevant spec files and summarizes them inline? The Lite-tier version (README.md, Adoption Tiers) can be informal — this command may not be needed at all until a build graduates to Full.
