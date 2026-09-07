# Charter-Driven Development — Root Pointer

This file is loaded automatically by Claude Code at the start of every session in this repository.

**Read this first, then `README.md`, then `specs/00-Charter/charter.md`.** Do not write code before the Charter and the eight standards files in `specs/00-Charter/standards/` have been read for the capability you're about to touch.

## What this repository is

If you're seeing this file inside a real project, this is a project built using the Charter-Driven Development (CDD) framework — see `README.md` for the full spec. Your job in this session is to build against `specs/`, one capability at a time, never skipping a Definition-of-Done checkpoint.

If you're seeing this file inside the CDD template repository itself (check: does `specs/00-Charter/charter.md` say "TEMPLATE — fill in per Part 0"?), your job is different: you're building out the framework's own tooling, not a product. See the "Next steps for this repository specifically" section at the bottom of `README.md`.

## The one rule that matters most

Never implement more than one capability, screen, or endpoint in a single pass without a Definition-of-Done checkpoint in between. If you're not sure whether something counts as "one capability," stop and ask rather than guessing generously.

## Commands available

- `/spec-check` — read the spec before writing code for a named capability
- `/dod-check` — walk the Definition of Done, evidence not assertion (optionally reinforced with cross-model verification — see `docs/Cross-Model-Verification.md`)
- `/new-capability` — scaffold a brand-new capability consistently
- `/adr` — record an architecture decision when one is made
- `/build-capability` — build one screen/endpoint/flow per pass, matched against its wireframe

## Agents available

- `spec-reviewer` — independent audit of finished work against `specs/`
- `architecture-reviewer` — Enterprise Architecture & Governance function, invoked on any new resource/service/data-flow
- `privacy-auditor` — Security function, invoked on any diff touching persistence, sync, networking, or a new integration
