---
layout: default
title: Home
---

# Charter-Driven Development (CDD)

A spec-driven governance framework for AI-assisted builds with Claude Code — one person or a full simulated team.

Write the specification first, precise enough to check — and never let Claude build more than one piece before that piece is verified against it. Everything in CDD — the folder structure, the ownership model, the tooling, the phase discipline — exists to make that one idea hold under real deadline pressure, on a build with several simulated squads or a build with exactly one person wearing all eight hats.

[View the full framework on GitHub &raquo;](https://github.com/pfsully/charter-driven-development){: .btn }
[Quick Start](quickstart.html){: .btn }

## Three guarantees

- **Nothing changes unread.** Every standard lives in a file, owned by a named function, version-controlled like code.
- **The audit trail is the commit history** — not a status deck or a wiki page that can quietly drift out of sync.
- **"Done" is an evidence requirement, not a self-report.** The Definition of Done is assembled from one concrete, checkable item contributed by each of eight owning functions — Enterprise Architecture & Governance, Strategy & Executive Intent, Product, UX, Security, Engineering, QA/Verification, and Infrastructure & Cloud Operations — never one function's opinion, and never Claude's own assertion that something "works."

This isn't a mandate to replace judgment with AI, or a claim that a solo builder needs to actually be eight people. It's the opposite — a way for one person (or a small handful) to get the discipline of eight independent functions checking each other's work, without needing to hire eight people to get it.

## The eight functions

Enterprise Architecture & Governance is the one asymmetry: it convenes the other seven on any root-level Charter change and owns the coherence of the whole system, without being able to override any other function's own domain.

| # | Function | Owns |
|---|---|---|
| 1 | Enterprise Architecture & Governance | Canonical data models, integration contracts, non-negotiable rules — governs the other seven |
| 2 | Strategy & Executive Intent | Business strategy, market position, executive sponsorship |
| 3 | Product | Capability inventory, domain rigor, acceptance framing |
| 4 | UX | Personas, journeys, accessibility, screen-level resilience |
| 5 | Security | Identity/access, data classification, audit requirements, compliance mapping |
| 6 | Engineering | Required patterns, non-functional requirements, standing tech defaults |
| 7 | QA/Verification | Acceptance criteria, required evidence, scrutiny of AI-assisted work |
| 8 | Infrastructure & Cloud Operations | Deployment, scaling, uptime/reliability, and the cost ceiling |

`ai-model-standards.md` remains a tier-independent "+1," jointly owned by Enterprise Architecture & Governance and Security once a capability ships a trained or fine-tuned model — a specialization of those two functions, not a ninth.

## Lite or Full

Lite and Full aren't two products — they're the same eight-function spine at two different amounts of ceremony on top. Most teams should start Lite.

| Dimension | Lite | Full |
|---|---|---|
| Charter | Non-negotiables only, one page | Full non-negotiables plus data-classification scheme |
| Standards files | All eight, a few sentences each | Full skeletons per the framework's Part 4 |
| Spec-check | Informal — read the relevant standards file first | `/spec-check` command, path-scoped per squad |
| Definition of Done | One shared checklist | One item per function, every time |
| Squads | None — one undivided capability list | Simulated squads, each with its own gap log |
| Phase sequencing | Ad hoc | MVP-style phases with explicit scope and a demo script |
| Wireframes | Optional, lightweight | Mandatory before a screen is built |
| Subagents | None, or just `spec-reviewer` | `spec-reviewer`, `privacy-auditor`, `architecture-reviewer` |

Moving from Lite to Full is a sequence of small, named additions — never a rewrite.

## Governance and compliance

CDD's Definition of Done and standards files map to real control frameworks — NIST AI RMF, NYDFS, NAIC model governance — for teams that need to show a governance body or examiner exactly where the process satisfies a requirement. See the [Regulatory Assessment](https://github.com/pfsully/charter-driven-development/blob/main/docs/Regulatory-Assessment.md) on GitHub.

*This is a process-to-framework mapping, not legal advice — it isn't prepared or reviewed by an attorney and doesn't certify compliance for any specific organization or system. Consult qualified legal counsel for actual compliance decisions.*

## Read more

- [Quick Start](quickstart.html) — the four steps to kick off a new build
- [Full framework document (README)](https://github.com/pfsully/charter-driven-development#readme) — Executive Summary, adoption tiers, folder structure, and all five parts
- [Regulatory Assessment](https://github.com/pfsully/charter-driven-development/blob/main/docs/Regulatory-Assessment.md)
- [Cross-Model Verification](https://github.com/pfsully/charter-driven-development/blob/main/docs/Cross-Model-Verification.md)
- [Spec templates](https://github.com/pfsully/charter-driven-development/tree/main/specs) — the eight-file standards skeleton (plus the additive `ai-model-standards.md`), ready to fill in
