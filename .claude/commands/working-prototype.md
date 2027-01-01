---
description: Make a working prototype of a draft design, so the owner can try it before any product code is written
argument-hint: "<screen, flow or interface, and what you want to find out>"
---
Working prototype for: $ARGUMENTS

Follow `docs/Working-Prototypes.md`. This command writes a throwaway prototype and design files, never product code.

1. **Is it worth one?** Name the single question it will answer. If a wireframe or a picture would answer it (§1), say so and stop. If the work is Tier 3 and the owner hasn't said yes, stop.
2. **Wireframe first.** Find the screen's wireframe in `specs/03-User-Experience/wireframes/`. If there is none, run `/new-capability`. Draft is fine here.
3. **Pick the kind** (§2) from what is being built: a web app, a PC app, a phone app, a service, a command-line tool or a report. Use the quickest kind that can answer the question. If a web page can't (files, windows, hardware, delay), say what would, and what that costs.
4. **Settle the first release.** For every control: the same, different, shown but not working yet, or not there. Take it from the spec and the plan, and ask the owner where they don't say. Never guess from what the prototype happens to do.
5. **Make it.** Copy `templates/working-prototype.html` to `specs/03-User-Experience/prototypes/<screen>-prototype.html`, or raise the number in the existing one. For anything that isn't a web page, make a folder there, and have it show the same facts in its own way (§3). Fill in the facts first. Then make the one task work from start to finish, with believable and awkward made-up data, and a way to reach empty, loading, failed and very full. No real data, accounts, services or borrowed names and artwork.
6. **Check it.** For a web page, run `python3 scripts/prototype-check.py <file>` until it prints `ok`. Then use every part where it will be used, at the sizes people use, by keyboard as well as by mouse or touch, in both views.
7. **Send it.** In this order: what it is and where it runs, that it isn't in the product, the link or how to open it, the question, the tasks, what is a stand-in, and what the first release won't have. Say what you tested it on.
8. **Take the answer.** Record each round in a copy of `templates/PROTOTYPE_REVIEW.md`. Trying it isn't approving it: update the wireframe to match, then ask for a yes that names the prototype's number and what it covers (§6). Only then mark the wireframe **Approved** and give the work its row in the live plan.

```
PROTOTYPE: <screen>, prototype <number>     Status: draft | approved | superseded
Question: <one sentence>
Runs in: <where>     Check: <what prototype-check printed, or "not a web page">     Tried on: <browser, computer or device, or "simulated only">
Stand-ins: <list>
First release differs: <list, or "nothing">
Can't tell you: <list>
Needs the owner: <tasks to try, or the yes to give>
```
