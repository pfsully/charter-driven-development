---
description: Make a playable sample of a draft design, so the owner can try it before any product code is written
argument-hint: "<screen or control, and what you want to find out>"
---
Playable sample for: $ARGUMENTS

Follow `docs/Playable-Samples.md`. This command writes a throwaway sample and design files, never product code.

1. **Is it worth one?** Name the single question it will answer. If a wireframe or a picture would answer it (§1), say so and stop. If the work is Tier 3 and the owner hasn't said yes, stop.
2. **Wireframe first.** Find the screen's wireframe in `specs/03-User-Experience/wireframes/`. If there is none, run `/new-capability`. Draft is fine here.
3. **Pick the kind** (§2). If the question is about delay, hardware or performance, a web page can't answer it: say what would, and what that costs.
4. **Settle the first release.** For every control: the same, different, shown but not working yet, or not there. Take it from the spec and the plan, and ask the owner where they don't say. Never guess from what the sample happens to do.
5. **Make it.** Copy `templates/playable-sample.html` to `specs/03-User-Experience/samples/<screen>-sample.html`, or raise the number in the existing one. Fill in the facts first, then build only what the question needs, with realistic made-up content. No real data, accounts, services or borrowed names and artwork.
6. **Check it.** Run `python3 scripts/sample-check.py <file>` until it prints `ok`. Then open it at the target screen size and use every control, in both views.
7. **Send it.** In this order: what it is and where it runs, that it isn't in the product, the link or how to open it, the question, the tasks, what is a stand-in, and what the first release won't have. Say what you tested it on.
8. **Take the answer.** Record each round in a copy of `templates/SAMPLE_REVIEW.md`. Trying it isn't approving it: update the wireframe to match, then ask for a yes that names the sample's number and what it covers (§6). Only then mark the wireframe **Approved** and give the work its row in the live plan.

```
SAMPLE: <screen>, sample <number>     Status: draft | approved | superseded
Question: <one sentence>
Runs in: <where>     Check: <what sample-check printed>     Tried on: <device, or "simulated only">
Stand-ins: <list>
First release differs: <list, or "nothing">
Can't tell you: <list>
Needs the owner: <tasks to try, or the yes to give>
```
