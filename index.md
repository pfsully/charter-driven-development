---
layout: default
title: Home
---

<style>
:root{
  --cdd-blue:#155799;
  --cdd-green:#159957;
  --cdd-border:#dce6f0;
  --cdd-bg-soft:#f3f6fa;
  --cdd-text:#606c71;
}
.cdd-section-intro{color:var(--cdd-text);margin-bottom:1.5rem;}

.cdd-icon-badge{width:46px;height:46px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,var(--cdd-blue),var(--cdd-green));color:#fff;flex-shrink:0;}
.cdd-icon-badge svg{width:24px;height:24px;stroke:#fff;fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;}

.cdd-guarantees{display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem;margin:1.5rem 0 2rem;}
.cdd-two{grid-template-columns:repeat(2,1fr);}
.cdd-guarantee-card{background:#fff;border:1px solid var(--cdd-border);border-radius:12px;padding:1.5rem;box-shadow:0 2px 10px rgba(21,87,153,.06);transition:transform .15s ease,box-shadow .15s ease;}
.cdd-guarantee-card:hover{transform:translateY(-3px);box-shadow:0 8px 20px rgba(21,87,153,.12);}
.cdd-guarantee-card .cdd-icon-badge{margin-bottom:.9rem;}
.cdd-guarantee-card h4{margin:0 0 .4rem;font-size:1.05rem;color:#2a3439;}
.cdd-guarantee-card p{margin:0;font-size:.92rem;color:var(--cdd-text);}

.cdd-ea-card{display:flex;align-items:center;gap:1.5rem;background:linear-gradient(120deg,rgba(21,87,153,.06),rgba(21,153,87,.06));border:1px solid var(--cdd-border);border-radius:14px;padding:1.75rem;margin:1.5rem 0 0;}
.cdd-ea-card .cdd-icon-badge{width:64px;height:64px;}
.cdd-ea-card .cdd-icon-badge svg{width:32px;height:32px;}
.cdd-ea-card h4{margin:0 0 .35rem;font-size:1.2rem;color:#1a2a33;}
.cdd-ea-card p{margin:0;font-size:.95rem;color:var(--cdd-text);}
.cdd-ea-badge{display:inline-block;font-size:.7rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--cdd-blue);background:#fff;border:1px solid var(--cdd-border);border-radius:99px;padding:.2rem .6rem;margin-bottom:.5rem;}

.cdd-governs-connector{display:flex;flex-direction:column;align-items:center;gap:.1rem;margin:.7rem 0;color:#8b98a1;font-size:.75rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;}
.cdd-governs-connector svg{width:16px;height:16px;stroke:var(--cdd-border);fill:none;stroke-width:2;}

.cdd-functions-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:1.1rem;margin-bottom:.5rem;}
.cdd-func-card{background:#fff;border:1px solid var(--cdd-border);border-radius:12px;padding:1.25rem;box-shadow:0 2px 10px rgba(21,87,153,.05);transition:transform .15s ease,box-shadow .15s ease;}
.cdd-func-card:hover{transform:translateY(-3px);box-shadow:0 8px 18px rgba(21,87,153,.12);}
.cdd-func-num{font-size:.72rem;font-weight:700;color:var(--cdd-blue);letter-spacing:.05em;}
.cdd-func-card .cdd-icon-badge{width:38px;height:38px;margin:.5rem 0 .7rem;}
.cdd-func-card .cdd-icon-badge svg{width:20px;height:20px;}
.cdd-func-card h4{margin:0 0 .35rem;font-size:.98rem;color:#2a3439;}
.cdd-func-card p{margin:0;font-size:.85rem;color:var(--cdd-text);}
.cdd-func-card code{font-size:.75rem;background:var(--cdd-bg-soft);padding:.1rem .35rem;border-radius:.3rem;}

.cdd-workflow{display:grid;grid-template-columns:repeat(3,1fr);gap:1.1rem;margin:1.75rem 0;counter-reset:step;}
.cdd-wf-step{position:relative;background:#fff;border:1px solid var(--cdd-border);border-radius:12px;padding:1.3rem 1rem 1.1rem;text-align:center;box-shadow:0 2px 8px rgba(21,87,153,.05);}
.cdd-wf-step::before{counter-increment:step;content:counter(step);position:absolute;top:-10px;left:50%;transform:translateX(-50%);width:22px;height:22px;border-radius:50%;background:linear-gradient(135deg,var(--cdd-blue),var(--cdd-green));color:#fff;font-size:.72rem;font-weight:700;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(21,87,153,.3);}
.cdd-wf-step .cdd-icon-badge{width:42px;height:42px;margin:.4rem auto .6rem;}
.cdd-wf-step .cdd-icon-badge svg{width:22px;height:22px;}
.cdd-wf-step h5{margin:0 0 .3rem;font-size:.88rem;color:#2a3439;}
.cdd-wf-step p{margin:0;font-size:.78rem;color:var(--cdd-text);}

@media (max-width:900px){
  .cdd-guarantees,.cdd-two{grid-template-columns:1fr;}
  .cdd-functions-grid{grid-template-columns:repeat(2,1fr);}
  .cdd-workflow{grid-template-columns:repeat(2,1fr);}
  .cdd-ea-card{flex-direction:column;text-align:center;}
}
@media (max-width:640px){
  .cdd-functions-grid{grid-template-columns:1fr;}
  .cdd-workflow{grid-template-columns:1fr;}
}
</style>

<svg style="display:none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<symbol id="i-doc" viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="2"/><line x1="8" y1="9" x2="16" y2="9"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/></symbol>
<symbol id="i-branch" viewBox="0 0 24 24"><circle cx="6" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="12" r="2"/><line x1="6" y1="8" x2="6" y2="16"/><line x1="6" y1="12" x2="16" y2="12"/></symbol>
<symbol id="i-clip-check" viewBox="0 0 24 24"><rect x="6" y="4" width="12" height="17" rx="2"/><rect x="9" y="2" width="6" height="3" rx="1"/><polyline points="9,13 11,15 15,10"/></symbol>
<symbol id="i-sitemap" viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="4" rx="1"/><line x1="12" y1="7" x2="12" y2="11"/><line x1="5" y1="11" x2="19" y2="11"/><line x1="5" y1="11" x2="5" y2="15"/><line x1="19" y1="11" x2="19" y2="15"/><rect x="2" y="15" width="6" height="4" rx="1"/><rect x="9" y="15" width="6" height="4" rx="1"/><rect x="16" y="15" width="6" height="4" rx="1"/></symbol>
<symbol id="i-compass" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><polygon points="15,9 13,13 9,15 11,11"/></symbol>
<symbol id="i-cube" viewBox="0 0 24 24"><polygon points="12,3 20,7.5 20,16.5 12,21 4,16.5 4,7.5"/><line x1="12" y1="3" x2="12" y2="12"/><line x1="4" y1="7.5" x2="12" y2="12"/><line x1="20" y1="7.5" x2="12" y2="12"/></symbol>
<symbol id="i-layout" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="9" x2="9" y2="20"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><polygon points="12,3 19,6 19,12 12,21 5,12 5,6"/></symbol>
<symbol id="i-brackets" viewBox="0 0 24 24"><polyline points="9,8 4,12 9,16"/><polyline points="15,8 20,12 15,16"/></symbol>
<symbol id="i-magnifier-check" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6"/><line x1="14.5" y1="14.5" x2="20" y2="20"/><polyline points="7,10 9,12 13,7"/></symbol>
<symbol id="i-cloud" viewBox="0 0 24 24"><circle cx="8" cy="13" r="4"/><circle cx="13" cy="10" r="5"/><circle cx="17" cy="13" r="3.5"/><rect x="5" y="13" width="15" height="6" rx="3"/></symbol>
<symbol id="i-chip" viewBox="0 0 24 24"><rect x="7" y="7" width="10" height="10" rx="1"/><line x1="9" y1="3" x2="9" y2="7"/><line x1="12" y1="3" x2="12" y2="7"/><line x1="15" y1="3" x2="15" y2="7"/><line x1="9" y1="17" x2="9" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/><line x1="15" y1="17" x2="15" y2="21"/><line x1="3" y1="9" x2="7" y2="9"/><line x1="3" y1="12" x2="7" y2="12"/><line x1="3" y1="15" x2="7" y2="15"/><line x1="17" y1="9" x2="21" y2="9"/><line x1="17" y1="12" x2="21" y2="12"/><line x1="17" y1="15" x2="21" y2="15"/></symbol>
<symbol id="i-speech" viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="10" rx="2"/><polygon points="7,15 7,19 11,15"/></symbol>
<symbol id="i-flag" viewBox="0 0 24 24"><line x1="6" y1="3" x2="6" y2="21"/><polygon points="6,4 17,4 14,8 17,12 6,12"/></symbol>
<symbol id="i-folder" viewBox="0 0 24 24"><polygon points="3,7 9,7 11,9 21,9 21,18 3,18"/></symbol>
<symbol id="i-hammer" viewBox="0 0 24 24"><g transform="rotate(45 17 7)"><rect x="13" y="4" width="8" height="6" rx="1"/><line x1="17" y1="10" x2="17" y2="21"/></g></symbol>
<symbol id="i-circle-check" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><polyline points="8,12.5 10.5,15 16,9"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="13" r="8"/><line x1="12" y1="13" x2="12" y2="8"/><line x1="12" y1="13" x2="16" y2="15"/></symbol>
<symbol id="i-chevron-down" viewBox="0 0 24 24"><polyline points="6,9 12,15 18,9"/></symbol>
</svg>

# Charter-Driven Development (CDD)

A spec-driven governance framework for AI-assisted builds with Claude Code — one person or a full simulated team.

Write the specification first, precise enough to check — and never let Claude build more than one piece before that piece is verified against it. Everything in CDD — the folder structure, the ownership model, the tooling, the phase discipline — exists to make that one idea hold under real deadline pressure, on a build with several simulated squads or a build with exactly one person wearing all eight hats.

[View the full framework on GitHub &raquo;](https://github.com/pfsully/charter-driven-development){: .btn }
[Quick Start](quickstart.html){: .btn }

## Three guarantees

<div class="cdd-guarantees">
  <div class="cdd-guarantee-card">
    <div class="cdd-icon-badge"><svg><use href="#i-doc" xlink:href="#i-doc"/></svg></div>
    <h4>Nothing changes unread</h4>
    <p>Every standard lives in a file, owned by a named function, version-controlled like code.</p>
  </div>
  <div class="cdd-guarantee-card">
    <div class="cdd-icon-badge"><svg><use href="#i-branch" xlink:href="#i-branch"/></svg></div>
    <h4>The audit trail is the commit history</h4>
    <p>Not a status deck or a wiki page that can quietly drift out of sync.</p>
  </div>
  <div class="cdd-guarantee-card">
    <div class="cdd-icon-badge"><svg><use href="#i-clip-check" xlink:href="#i-clip-check"/></svg></div>
    <h4>"Done" is evidence, not a self-report</h4>
    <p>Assembled from one concrete, checkable item contributed by each of eight owning functions — never one function's opinion, and never Claude's own assertion that something "works."</p>
  </div>
</div>

This isn't a mandate to replace judgment with AI, or a claim that a solo builder needs to actually be eight people. It's the opposite — a way for one person (or a small handful) to get the discipline of eight independent functions checking each other's work, without needing to hire eight people to get it.

## The eight functions

Enterprise Architecture & Governance is the one asymmetry: it convenes the other seven on any root-level Charter change and owns the coherence of the whole system, without being able to override any other function's own domain.

<div class="cdd-ea-card">
  <div class="cdd-icon-badge"><svg><use href="#i-sitemap" xlink:href="#i-sitemap"/></svg></div>
  <div>
    <span class="cdd-ea-badge">Function 1 &middot; Governs the other seven</span>
    <h4>Enterprise Architecture &amp; Governance</h4>
    <p>Canonical data models, integration contracts, non-negotiable architecture rules. <code>ea-standards.md</code></p>
  </div>
</div>

<div class="cdd-governs-connector">
  <svg viewBox="0 0 24 24"><use href="#i-chevron-down" xlink:href="#i-chevron-down"/></svg>
  governs
</div>

<div class="cdd-functions-grid">
  <div class="cdd-func-card">
    <div class="cdd-func-num">FUNCTION 2</div>
    <div class="cdd-icon-badge"><svg><use href="#i-compass" xlink:href="#i-compass"/></svg></div>
    <h4>Strategy &amp; Executive Intent</h4>
    <p>Business strategy, market position, executive sponsorship. <code>strategy-standards.md</code></p>
  </div>
  <div class="cdd-func-card">
    <div class="cdd-func-num">FUNCTION 3</div>
    <div class="cdd-icon-badge"><svg><use href="#i-cube" xlink:href="#i-cube"/></svg></div>
    <h4>Product</h4>
    <p>Capability inventory, domain rigor, acceptance framing. <code>business-capability-standards.md</code></p>
  </div>
  <div class="cdd-func-card">
    <div class="cdd-func-num">FUNCTION 4</div>
    <div class="cdd-icon-badge"><svg><use href="#i-layout" xlink:href="#i-layout"/></svg></div>
    <h4>UX</h4>
    <p>Personas, journeys, accessibility, screen-level resilience. <code>ux-standards.md</code></p>
  </div>
  <div class="cdd-func-card">
    <div class="cdd-func-num">FUNCTION 5</div>
    <div class="cdd-icon-badge"><svg><use href="#i-shield" xlink:href="#i-shield"/></svg></div>
    <h4>Security</h4>
    <p>Identity/access, data classification, audit requirements, framework mapping. <code>security-standards.md</code></p>
  </div>
  <div class="cdd-func-card">
    <div class="cdd-func-num">FUNCTION 6</div>
    <div class="cdd-icon-badge"><svg><use href="#i-brackets" xlink:href="#i-brackets"/></svg></div>
    <h4>Engineering</h4>
    <p>Required patterns, non-functional requirements, standing tech defaults. <code>dev-standards.md</code></p>
  </div>
  <div class="cdd-func-card">
    <div class="cdd-func-num">FUNCTION 7</div>
    <div class="cdd-icon-badge"><svg><use href="#i-magnifier-check" xlink:href="#i-magnifier-check"/></svg></div>
    <h4>QA / Verification</h4>
    <p>Acceptance criteria, required evidence, scrutiny of AI-assisted work. <code>qa-verification-standards.md</code></p>
  </div>
  <div class="cdd-func-card">
    <div class="cdd-func-num">FUNCTION 8</div>
    <div class="cdd-icon-badge"><svg><use href="#i-cloud" xlink:href="#i-cloud"/></svg></div>
    <h4>Infrastructure &amp; Cloud Ops</h4>
    <p>Deployment, scaling, uptime/reliability, and the cost ceiling. <code>infra-ops-standards.md</code></p>
  </div>
  <div class="cdd-func-card">
    <div class="cdd-func-num">+1 &middot; ADDITIVE</div>
    <div class="cdd-icon-badge"><svg><use href="#i-chip" xlink:href="#i-chip"/></svg></div>
    <h4>AI / ML Model Governance</h4>
    <p>Joint EA + Security specialization, not a ninth. <code>ai-model-standards.md</code></p>
  </div>
</div>

## How a build runs

<div class="cdd-workflow">
  <div class="cdd-wf-step">
    <div class="cdd-icon-badge"><svg><use href="#i-speech" xlink:href="#i-speech"/></svg></div>
    <h5>Intake</h5>
    <p>Plain-language description, non-negotiables surfaced</p>
  </div>
  <div class="cdd-wf-step">
    <div class="cdd-icon-badge"><svg><use href="#i-flag" xlink:href="#i-flag"/></svg></div>
    <h5>Charter</h5>
    <p>Non-negotiables written down, never re-litigated</p>
  </div>
  <div class="cdd-wf-step">
    <div class="cdd-icon-badge"><svg><use href="#i-folder" xlink:href="#i-folder"/></svg></div>
    <h5>Standards files</h5>
    <p>All eight functions filled in, even in skeleton form</p>
  </div>
  <div class="cdd-wf-step">
    <div class="cdd-icon-badge"><svg><use href="#i-hammer" xlink:href="#i-hammer"/></svg></div>
    <h5>Build</h5>
    <p>One capability at a time, matched to its wireframe</p>
  </div>
  <div class="cdd-wf-step">
    <div class="cdd-icon-badge"><svg><use href="#i-circle-check" xlink:href="#i-circle-check"/></svg></div>
    <h5>Definition of Done</h5>
    <p>Evidence per function, never an assertion</p>
  </div>
  <div class="cdd-wf-step">
    <div class="cdd-icon-badge"><svg><use href="#i-clock" xlink:href="#i-clock"/></svg></div>
    <h5>Audit trail</h5>
    <p>The commit history itself, not a status deck</p>
  </div>
</div>

## Try it before it's built

Some design questions can't be answered by looking: can someone finish the job without help, is the third step one too many, what happens with 300 rows instead of six? For those, a small working prototype comes before any product code, whether the product is a web app, a PC app, a phone app or a service. The prototype does the job with made-up data, and says what is real, what is a stand-in, and what the first release will have.

[Try the example: a small web app](templates/working-prototype.html){: .btn }
[How working prototypes work](working-prototypes.html){: .btn }

## Two releases, two bars

A build for people who agreed to test isn't held to the same bar as a release to people who didn't. Neither ships with a critical problem.

<div class="cdd-guarantees cdd-two">
  <div class="cdd-guarantee-card">
    <div class="cdd-icon-badge"><svg><use href="#i-magnifier-check" xlink:href="#i-magnifier-check"/></svg></div>
    <h4>UAT release</h4>
    <p>For the owner and invited testers. Small known problems are allowed, once the owner has read what each one looks like and said yes for that build.</p>
  </div>
  <div class="cdd-guarantee-card">
    <div class="cdd-icon-badge"><svg><use href="#i-circle-check" xlink:href="#i-circle-check"/></svg></div>
    <h4>Production release</h4>
    <p>For everyone. Every test run and passing, a clean install and an upgrade proved with realistic data, and all eight functions signed.</p>
  </div>
</div>

[How release testing works](release-testing.html)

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
| Working prototypes | Optional, from the starter file | Offered when a design has to be used to be judged |
| Subagents | None, or just `spec-reviewer` | `spec-reviewer`, `privacy-auditor`, `architecture-reviewer` |

Moving from Lite to Full is a sequence of small, named additions — never a rewrite.

## Governance and compliance

CDD's Definition of Done and standards files map to real control frameworks — NIST AI RMF, NYDFS, NAIC model governance — for teams that need to show a governance body or examiner exactly where the process satisfies a requirement. See the [Regulatory Assessment](https://github.com/pfsully/charter-driven-development/blob/main/docs/Regulatory-Assessment.md) on GitHub.

*This is a process-to-framework mapping, not legal advice — it isn't prepared or reviewed by an attorney and doesn't certify compliance for any specific organization or system. Consult qualified legal counsel for actual compliance decisions.*

## Read more

- [Quick Start](quickstart.html) — the four steps to kick off a new build
- [Full framework document (README)](https://github.com/pfsully/charter-driven-development#readme) — Executive Summary, adoption tiers, folder structure, and all five parts
- [Working Prototypes](working-prototypes.html) — trying a design before it is built, with an example you can use
- [Release Testing](release-testing.html) — what a UAT build and a production release each have to pass
- [Regulatory Assessment](https://github.com/pfsully/charter-driven-development/blob/main/docs/Regulatory-Assessment.md)
- [Cross-Model Verification](https://github.com/pfsully/charter-driven-development/blob/main/docs/Cross-Model-Verification.md)
- [Spec templates](https://github.com/pfsully/charter-driven-development/tree/main/specs) — the eight-file standards skeleton (plus the additive `ai-model-standards.md`), ready to fill in
