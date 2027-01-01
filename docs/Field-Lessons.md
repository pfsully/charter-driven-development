# Field lessons: running Charter-Driven Development on a large, multi-machine build

These practices came out of a long build run with this method: a real-time product with a dozen modules, one owner, an AI build lane on
a workstation, a second test machine, and a cloud lane for specs and design. They are written generically; adopt the ones that fit.

## 1. Routing every request before touching anything
Sort each request into a tier first, and take the higher tier when it fits two.

| Tier | What it is | What happens |
|---|---|---|
| 1 | Words, polish, a bug inside one squad's paths | Fix it in one pass: gap-log row, spec line if behaviour changes, failing-first test, build, close. Report after |
| 2 | A new feature or screen | Capability + spec + wireframe; stop only for the wireframe, a real architectural doubt, or a cross-squad change |
| 3 | Charter, security, data classes, a shared contract | Stop before code; put an ADR or amendment to the owner |

Inside a request, each decision is **A (ask first)** or **B (apply the safest charter-allowed choice and list it in one checkpoint
digest the owner can reverse in one reply)**. Always A: architecture, data migration or deletion, pricing, security and legal rules,
a new screen's wireframe, and any test change that loosens anything.

## 2. Batched sign-offs, never shorter tests
Two or three related capabilities may be signed together: each keeps its own failing-first tests, then one full run, one simulator
run, one overnight UI run and one sign-off sheet cover the batch. Batching saves runs; it never shortens a test or loosens a limit.

## 3. Lanes with single owners
- **Build lane** (the machine with the toolchain): code, builds, merges, the project plan.
- **Test machine:** all simulator, timing and GUI suites, driven over SSH.
- **Design lane** (a cloud session): specs, wireframes, ADRs, the website, research.
Each artifact has exactly one writer (for example, only the build lane edits the plan). Questions go to the lane that owns the answer,
so the owner never gets two different answers to one question.

## 4. Reserve numbers
ADR, wireframe and QA numbers collide when two lanes draft at once. Reserve ranges or name the lane that issues each series, and note
the reservation in the document itself ("this number is reserved for the design lane").

## 5. QA triage that never stops a gate
P0 (silent data loss, crash, wrong target): fixed at the start of the next step. P1 (a gap an upcoming step covers): added to that
step's acceptance criteria. P2: backlog. Never interrupt a running gate unless it is a P0 in the step in hand, and no P0 or P1 closes
without an automated test that recreates the exact scenario and fails without the fix.

## 6. Guardrails as scripts, preflight before unattended runs
Put naming, IP and architecture rules into one script run before every commit, so they can't drift. Before an unattended GUI run, a
preflight script checks the machine (dialogs open, screen lock, sleep settings) and **classifies a failure as machine or product**, so a
locked screen is never reported as a failing app.

## 7. Measure sizes, treat dates as forecasts
Size work from measured throughput (minutes per capability, hours per merge round), not from old estimates. Plan dates are forecasts:
when an item finishes, the next approved item starts at once. The design lane keeps enough approved work queued that no machine idles.

## 8. Approve with pictures: high-fidelity renders
A text wireframe settles regions and states; a render settles look and feel. For every screen, keep an HTML/CSS source and a PNG render
beside the wireframe, with placeholder content only, and approve against the render. Renders are cheap to iterate (headless browser
screenshot) and stop "that's not what I meant" after build. When a design has to be used to be judged, go one step further and let the
owner use it: [Working Prototypes](Working-Prototypes.md). One lesson from doing so: a good prototype is easily taken for the product, and its
extras for promises, so it has to say what it is and what the first release will have.

## 9. Decision cards and a decision log
Put each owner decision as one question with 2–4 options and one recommendation. Record every answer the same day, in a dated log line:
`DECIDED <UTC time> <date> (owner, card "<option>"): <what> — <where it's recorded>`. A later session reads the log instead of asking again.

## 10. Automated checks instead of approval gates
Where a rule can be checked mechanically (no brand names in UI text, originality of art, licence allowlists), make the check automatic
and pair it with the owner's approval, instead of adding a human gate that only re-reads what a script can.

## 11. Budget checkpoints
When credits or compute are limited, say so in the plan: which heavy steps (parallel reviewers, full suites) run when, and put the
owner's waiting-on fixes first.

## 12. Planned joining steps
When parallel work must come together, plan the join as its own step (merge order, then one full run), rather than discovering it.

## 13. Licences: build time vs shipped
Separate tools used at build time from code and content that ships. Keep one allowlist for what ships, check provenance for every bundled
asset, and record attributions in one generated file.

## 14. Machine learning items
- **Gate 0 is the licence** of the model, its weights and its training data, before any code.
- **Evaluate first:** write the measurement (accuracy, speed on the target device) before integrating.
- **Reproducibility:** pin versions and hashes of models and conversion tools.
- **Model card:** what it does, what it was trained on, limits, and on-device cost.
- An on-device model should only **pick from a closed list of actions with bounded values**; it never invents a setting.

## 15. Approved is not scheduled
The costliest misses were not bad builds. They were good specs, approved and filed, that no plan row named, found weeks later when the
owner asked for them. Check for them on a schedule: [Backlog Review](Backlog-Review.md).

## 16. Tuning something against real examples
For work judged by its output (an importer, a parser, a recognizer), a green unit suite says little about the next real input.
- **Score before and after** on the same set of real examples, and keep both numbers. A change that lifts one example and drops three
  others is visible only this way.
- **One item at a time:** when feedback is about one example, rerun and check that one closely, then do a quick pass over the rest to see
  that they still work. Save the full regression run for the batch.
- **Every complaint becomes a case** in the set, so it can't return unnoticed.
- **Real inputs stay private and unchanged:** work on copies, and commit only made-up or licensed examples.

## 17. Test-machine setup
See [runbooks/Test-Machine.md](../runbooks/Test-Machine.md).
