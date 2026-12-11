# Strategy & Executive Intent Standards

**TEMPLATE — fill in per README.md Part 4, §2. In this template repository, this file stays a template.**

Rules are numbered `ST-<n>`. Replace every `<placeholder>`.

## Business strategy and market position
(Why this system exists from the business's point of view — the
competitive position it's meant to serve, not the feature list.)

### ST-1 Who it's for
<Primary users>, who need <need>. Not for <who it is deliberately not for>.

### ST-2 What it must never fail at
The one property users choose this system for: <e.g. correctness, availability, privacy, speed>. A change that risks it is refused, however good it is otherwise.

### ST-3 How it earns
<Business model: free, paid, subscription, internal cost-saving>. Every promise made to users about it must be delivered by the code.

### ST-4 What it isn't
<Adjacent products or features it will not become>.

## Executive sponsorship and intent
(What the executive sponsor actually meant when this was greenlit —
captured as a real, checkable artifact, not left to survive only in a
kickoff meeting nobody wrote down.)

### ST-5 The sponsor's words
- Sponsor: <name or role>
- Date greenlit: <date>
- Intent, quoted: "<...>"
- Success looks like: <measurable outcome>

## Drift detection
(How this file is checked against what's actually being built, so a
capability that satisfies every other standards file perfectly but has
quietly drifted from why it was funded gets caught here, not months
later.)

### ST-6 Every capability traces to intent
Each new capability names the `ST-<n>` rule it serves (`/new-capability`, step 3). `spec-reviewer` checks the trace at every `/dod-check` (signature 2).

## Owned by
Strategy / Executive sponsor (or: the founder/lead, wearing this hat).
Reviewed every [cadence], and any time a capability's actual behavior
is compared against this file's stated intent.
