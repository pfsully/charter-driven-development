# Playable Samples: try the design before it is built

A wireframe says what is on a screen. A picture says what it looks like. Neither says whether a dial turns comfortably under a thumb,
whether a sound comes at the right moment, or whether the third step of a form is one step too many. People find that out by using the
thing, and if the first thing they can use is the finished build, they find it out at the most expensive moment.

A **playable sample** is a small, working stand-in for one design question, made before any product code, that the owner can open on the
device the product is for and use with their own hands. It is part of the design step, beside the wireframe. It never replaces the
wireframe, and its code never becomes the product.

Its danger is that it is convincing. Someone can take it for the product, or approve a feature that only the sample has. So every sample
says, on its face, **where it runs, what is real, what is a stand-in, and what the first release will actually have**.

## 1. Words, a picture, or a sample?

Use the cheapest one that can answer the question.

| Step | Settles | Use it |
|---|---|---|
| **Wireframe** (words and a sketch) | What is on the screen, in which states, and what each control does | Always, for every new screen or region (`ux-standards.md`, UX-7) |
| **Picture** (a render) | Look, style, spacing, proportion | When the look matters |
| **Playable sample** | How it feels, moves, sounds and flows | When the answer is in the hands or ears, not the eyes |

Make a sample when at least one of these is true:

- the control is touched, dragged, held or played, or must be reached with one hand or used without looking;
- timing, motion or sound is part of the design;
- the task takes several steps, and the worry is getting lost between them;
- two designs look equally good in pictures;
- a wrong guess would be expensive to rebuild;
- the owner says "I can't tell until I try it."

Skip it for a screen that only shows information, a copy change, or a control the product already has. Those are finished sooner than a
sample of them.

**A sample answers one question,** written down before it is made: "Is turning a dial a quick way to set the time with one thumb?" With no
question there is no way to know when it has done its job. If it can't be ready in about a day, the question is too big: split it.

## 2. Pick the kind that can answer the question

| Kind | Good for | Can't tell you |
|---|---|---|
| **Web page**, opened on the target device | Layout, size, reach, steps, wording, simple motion and sound | The product's real speed, delay, sound quality, battery use, or behavior in the background |
| **Device sample**: a separate throwaway app on the real hardware | Delay, feel under the finger, real sensors, connected equipment | Whether it works inside the product |
| **Part sample**: a real component of the product in a bare test screen | How something already built feels or sounds | Anything around it |

Start with a web page: it is quickest to make, change and open. Move to a device when the question is about delay, hardware or
performance. **A good feel in a browser isn't evidence of speed in the product, and neither is a bad one.**

## 3. The sample tells the truth about itself

[`templates/playable-sample.html`](../templates/playable-sample.html) does this from one block of facts. Any other kind of sample shows
the same things in its own way.

1. **A label that is always on screen:** it is a sample and not the product, where it runs, its number, and whether it is approved.
2. **Every control is accounted for,** twice. In the sample, it *works as designed* or is a *stand-in*. In the first release, it is the
   *same*, *different*, *shown but not working yet*, or *not there*. A stand-in or a difference has a note saying how.
3. **It opens as the first release.** What the first release won't have is dimmed or missing, exactly as it will be. A switch shows the
   later version, in another color, so nobody takes one for the other.
4. **What it can't tell you is listed.** Every sample has such a list. An empty one means nobody thought about it.
5. **The message that sends it says the same** in its first two lines: "This is a web page for trying the design. It isn't in the product."

If the plan for the first release changes, the sample's facts change that day, or the sample is marked out of date.
[`scripts/sample-check.py`](../scripts/sample-check.py) finds a control that the facts leave out, a stand-in with no explanation, a missing
label and anything that reaches outside the page. It can't tell whether a fact is true, and it can't see controls that a script draws.
Whoever made the sample checks those by using it.

## 4. Make it

`/playable-sample` walks through this.

1. **Write the question** and the wireframe's draft. The sample is drawn from the wireframe, so that both show the same design.
2. **Copy the starter** to `specs/03-User-Experience/samples/<screen>-sample.html`. Fill in the facts before the controls.
3. **Build only what the question needs.** Use the real sizes, words and number of items. Six tidy rows hide the problem that sixty cause.
4. **Keep it harmless.** Made-up data only. No accounts, keys, personal data or calls to real services, and no names, pictures or sounds
   that you have no right to use. It can't change anything in the product. If the sample must leave the project, treat it like any other
   document that does.
5. **Try it yourself,** every control, at the target screen size and with touch. Run `sample-check.py`. If you could only simulate the
   device, say so when you send it.

A sample is throwaway code, so it has no unit tests and needs no zero-warning build. That is only safe because of §7.

**It doesn't open a back door.** A Tier 3 change (`Intent-Auto-Routing-Protocol.md`) still waits for the owner's yes before any code, a
sample included.

## 5. Try it live

Ten minutes is enough. Use the real device, in the real place if that matters.

- **Give tasks, not a tour:** "Set 12 minutes with your thumb", not "here is the dial". Three to five tasks, listed in the sample.
- **Say nothing until they have tried.** Where they hesitate is the finding. Explaining it first hides it.
- **Then ask** what they expected, what surprised them, and what they would change.
- **Write down what happened,** not only what was said, with the sample's number: [`templates/SAMPLE_REVIEW.md`](../templates/SAMPLE_REVIEW.md).
- **Compare by using.** For two designs, put both in and do the same tasks in each, starting with a different one each time.
- **One person is enough to find problems, not to prove there are none.** When the owner isn't the typical user, also ask someone who is.

An owner working alone at a distance does the same from the message: the link, the tasks, and where to put the notes.

Each round of changes gets the next number. After three rounds on one question, stop and ask whether the idea is the problem.

## 6. Playing isn't approving

"I like it" about a sample can mean the look, the idea, or a feature that isn't planned until next year. So ask for a yes that names
what it covers:

> Approve sample 3 of the timer screen for the first release: the dial, start, pause and reset as you tried them, a recorded bell in place
> of the test chime, and Repeat shown but not working. Naming a timer comes later.

- **The yes covers that number.** A change to what it covers needs a new one.
- **It covers how the design looks, behaves and flows.** It doesn't cover the stand-ins, speed, security, or anything on the "can't tell
  you" list. Those are still proved in the product.
- **The wireframe is what gets Approved.** Before asking, update it to match the sample; when the owner says yes, mark it Approved and
  name the sample's number in it. `/build-capability` builds from the wireframe. Where the two differ, stop and ask.
- **The approval also places the work** in the live plan, like any other (`Backlog-Review.md`).

A sample that changed someone's mind has worked, even when the answer was no. Record why, so nobody draws it again next month.

## 7. From sample to product

- **The code stays behind.** It skipped the tests, error handling and architecture rules on purpose. Nothing is copied into the product,
  and the product never loads it. Build again, test first, to the standards.
- **The numbers come along.** Sizes, distances, timings, ranges and curves that felt right go into the wireframe or spec as acceptance
  criteria: "6 degrees a minute, 60 minutes at most", not "like the sample".
- **Every stand-in becomes work.** Each one, and each "different", "shown, not working yet" and "not there", has a row in the spec or the plan.
- **Each "can't tell you" becomes a test** of the real thing, if the product depends on it.
- **At `/dod-check`, use both side by side.** Do the sample's tasks in the build. Each difference is either in the approved wireframe or a finding.
- **Then retire it.** Mark the sample *superseded*, with what replaced it. An old sample left looking current will mislead someone.

## Lite tier

Keep four things: one written question, the label, the list of what is real and what the first release will have, and a yes that names
what it covers. The starter file gives you the middle two.
