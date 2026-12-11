# UX Standards

**Additive — required once real screens exist. See README.md Part 4, item 4 (UX) for the full wireframe specification requirements.**

**TEMPLATE — fill in for a new project. In this template repository, this file stays a template.** Rules are numbered `UX-<n>`. Replace every `<placeholder>`.

## Personas and journeys
(Who uses each screen/flow and what they're trying to accomplish.)

### UX-1 Personas
| Persona | Goal | Context of use | Key journeys |
|---|---|---|---|
| <Persona> | <what they're trying to get done> | <where, on what device, under what pressure> | <journey names> |

## Resilience and error-handling expectations
(How a screen/flow behaves under real conditions — direct link, app
relaunch, offline, permission denial — not just the happy path.)

### UX-2 Every screen has four states
Empty, loading, error and populated, each with the exact words shown. An error says what happened and what the user can do next.

### UX-3 Real conditions
Each screen states how it behaves on: direct entry or deep link, relaunch mid-task, no network, permission denied, <other condition specific to this system>.

## Accessibility and platform requirements
(Accessibility targets, supported devices/OS versions,
internationalization needs — stated per screen, not assumed.)

### UX-4 Accessibility target
<e.g. WCAG 2.2 AA or the platform's equivalent>. Every control has an accessible name; minimum target size <n>; colour is never the only signal.

### UX-5 Platforms and sizes
<Supported platforms, versions and screen sizes>. Each screen is checked at <smallest> and <largest>.

### UX-6 Words
<Voice and tone; reading level; languages supported>.

## Wireframes
A screen or flow is not buildable until its wireframe exists. See
README.md Part 4, item 4 (UX) for the full required structure: named
regions, data bindings per region, states, and actions.

### UX-7 The wireframe gate
No new screen is built, and no existing screen gains a region, before its wireframe is **Approved** by the owner. A wireframe is a file in `specs/03-User-Experience/wireframes/` with all five of:

1. **Regions**, named, with a sketch for each layout it must support.
2. **Data bindings**: which type and field feeds each region ("new" where nothing does yet).
3. **States**: empty, loading, error and populated, each with the words shown.
4. **Actions**: what each control does, and which command or endpoint it calls.
5. **Open questions**, or "none".

A wireframe starts as **Draft** and only the owner marks it **Approved**. Pausing for that approval is the one stop a Tier 2 request always makes (`docs/Intent-Auto-Routing-Protocol.md`).

## Owned by
UX (or: the founder/lead, wearing this hat). Reviewed every
[cadence], and before the first screen of any new capability is
built. Signed in the Definition of Done by `spec-reviewer` (signature 4).
