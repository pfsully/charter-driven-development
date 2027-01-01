# Working Prototypes: use the design before it is built

A wireframe says what is on a screen. A picture says what it looks like. Neither says whether someone can finish the job without help,
whether the third step is one too many, or what happens when there are 300 rows instead of six. People find that out by using the thing,
and if the first thing they can use is the finished build, they find it out at the most expensive moment.

A **working prototype** is a small, throwaway version of one part of a design that really does its job, with made-up data, before any
product code is written. The owner opens it where the product will be used and gets something done with it. It works for any kind of
software: a web app, a PC app, a phone app, or a service with no screen at all. It is part of the design step, beside the wireframe. It
never replaces the wireframe, and its code never becomes the product.

**Working** means the task can be finished. Buttons act, entries are checked, lists change, a mistake can be undone, and the empty,
loading and error states can be reached. Linked pictures with hot spots are still pictures.

Its danger is that it is convincing. Someone can take it for the product, or approve a feature that only the prototype has. So every
prototype says, on its face, **where it runs, what is real, what is a stand-in, and what the first release will actually have**.

## 1. Words, a picture, or a prototype?

Use the cheapest one that can answer the question.

| Step | Settles | Use it |
|---|---|---|
| **Wireframe** (words and a sketch) | What is on the screen, in which states, and what each control does | Always, for every new screen or region (`ux-standards.md`, UX-7) |
| **Picture** (a render) | Look, style, spacing, proportion | When the look matters |
| **Working prototype** | Whether the job can be done, and what doing it is like | When someone has to use it to judge it |

Make one when at least one of these is true:

- the task takes several steps, or moves between screens;
- people will do it many times a day, so each extra click counts;
- it depends on the data: long lists, missing values, clashes, mistakes to undo;
- it is dragged, typed at speed, used by keyboard, touched or heard;
- two designs look equally good in pictures;
- other teams or programs will build against it, and a wrong guess would be expensive to change;
- the owner says "I can't tell until I try it."

Skip it for a screen that only shows information, a copy change, or something the product already does elsewhere. Those are finished
sooner than a prototype of them.

**A prototype answers one question,** written down before it is made: "Can a manager clear the morning's requests without opening each
one?" With no question there is no way to know when it has done its job. If it can't be ready in about a day, the question is too big:
split it.

## 2. Match it to what is being built

| The product is | Prototype it as | Try it | It can't tell you |
|---|---|---|---|
| **A web app** | One page that runs in the browser with its data inside it | In the browsers and window sizes people use, by mouse and by keyboard | Speed with the real server and real data, sign-in, permissions, many people at once |
| **A PC app** | A web page for layout and flow. A small throwaway desktop app when the question is about menus, shortcuts, files, several windows or other programs | On the operating system people use, in a window the size they'd keep it | Installing, updating, and behaving well beside everything else on the computer |
| **A phone or tablet app** | A web page for layout, reach and flow. A throwaway app when the question is about delay, sensors or working in the background | On the real device, held the way people hold it | The store, battery use, notifications |
| **A service or API** | A stand-in that gives canned answers, including errors and slow ones | By writing the first real caller against it | Load, real data, security |
| **A command-line tool or script** | A script that takes the real commands and prints the real messages, changing nothing | In a terminal, by someone who hasn't read the help | What it does to real files |
| **A report or an automated message** | The finished output, made by hand from realistic data | By asking the reader to decide something from it | Whether the real data can produce it |

Start with the quickest kind that can answer the question, which is often a web page. **A prototype that feels fast or slow is no evidence
about the product's speed.**

## 3. The prototype tells the truth about itself

[`templates/working-prototype.html`](../templates/working-prototype.html) does this from one block of facts. Any other kind shows the same
things in its own way: a title bar, a first line of output, a header in each answer.

1. **A label that is always in view:** it is a prototype and not the product, where it runs, its number, and whether it is approved.
2. **Every part is accounted for,** twice. In the prototype, it *works as designed* or is a *stand-in*. In the first release, it is the
   *same*, *different*, *shown but not working yet*, or *not there*. A stand-in or a difference has a note saying how. Made-up data is a
   stand-in too.
3. **It opens as the first release.** What the first release won't have is dimmed or missing, exactly as it will be. A switch shows the
   later version, in another color, so nobody takes one for the other.
4. **What it can't tell you is listed.** Every prototype has such a list. An empty one means nobody thought about it.
5. **The message that sends it says the same** in its first two lines: "This is a prototype in a web page. It isn't the product."

If the plan for the first release changes, the prototype's facts change that day, or the prototype is marked out of date.
[`scripts/prototype-check.py`](../scripts/prototype-check.py) checks prototypes that are web pages. It finds a control that the facts leave
out, a stand-in with no explanation, a missing label and anything that reaches outside the page. It can't tell whether a fact is true, and
it can't see controls that a script creates from nothing. Whoever made the prototype checks those by using it.

## 4. Make it

`/working-prototype` walks through this.

1. **Write the question** and the wireframe's draft. The prototype is drawn from the wireframe, so that both show the same design.
2. **Start it.** For a web page, copy the starter to `specs/03-User-Experience/prototypes/<screen>-prototype.html`. Anything else gets its
   own folder there. Fill in the facts before the controls.
3. **Make the one task work from start to finish,** and nothing beyond what the question needs.
4. **Use believable data and awkward data:** real lengths, real amounts, a missing value, a clash. Six tidy rows hide the problem that 300
   cause. Give testers a way to switch to empty, loading, failed and very full.
5. **Keep it harmless.** Made-up data only. No accounts, keys, personal data or calls to real services, and no names, pictures or sounds
   that you have no right to use. It sends nothing and changes nothing in the product. If it must leave the project, treat it like any
   other document that does.
6. **Try it yourself,** every part, at the sizes people use, by keyboard as well as by mouse or touch. Run `prototype-check.py`. If you
   could only simulate the real setup, say so when you send it.

A prototype is throwaway code, so it has no unit tests and needs no zero-warning build. That is only safe because of §7.

**It doesn't open a back door.** A Tier 3 change (`Intent-Auto-Routing-Protocol.md`) still waits for the owner's yes before any code, a
prototype included.

## 5. Try it live

Ten minutes is enough. Use the real kind of computer or device, in the real place if that matters.

- **Give tasks, not a tour:** "Two people want the same week. Decide", not "here is the clash marker". Three to five tasks, listed in the
  prototype.
- **Say nothing until they have tried.** Where they hesitate is the finding. Explaining it first hides it.
- **Then ask** what they expected, what surprised them, and what they would change.
- **Write down what happened,** not only what was said, with the prototype's number:
  [`templates/PROTOTYPE_REVIEW.md`](../templates/PROTOTYPE_REVIEW.md).
- **Compare by using.** For two designs, do the same tasks in each, starting with a different one each time.
- **One person is enough to find problems, not to prove there are none.** When the owner isn't the typical user, also ask someone who is.

An owner working alone at a distance does the same from the message: the link, the tasks, and where to put the notes.

Each round of changes gets the next number. After three rounds on one question, stop and ask whether the idea is the problem.

## 6. Trying isn't approving

"I like it" about a prototype can mean the look, the idea, or a feature that isn't planned until next year. So ask for a yes that names
what it covers:

> Approve prototype 3 of the requests screen for the first release: search, approve, decline with a reason and undo as you tried them, and
> real email in place of the preview. "Approve all without a clash" is shown but not working. Keyboard shortcuts come later.

- **The yes covers that number.** A change to what it covers needs a new one.
- **It covers how the design looks, behaves and flows.** It doesn't cover the stand-ins, speed, security, or anything on the "can't tell
  you" list. Those are still proved in the product.
- **The wireframe is what gets Approved.** Before asking, update it to match the prototype; when the owner says yes, mark it Approved and
  name the prototype's number in it. `/build-capability` builds from the wireframe. Where the two differ, stop and ask. With no screen, the
  interface description in the spec plays this part.
- **The approval also places the work** in the live plan, like any other (`Backlog-Review.md`).

A prototype that changed someone's mind has worked, even when the answer was no. Record why, so nobody draws it again next month.

## 7. From prototype to product

- **The code stays behind.** It skipped the tests, error handling, security and architecture rules on purpose. Nothing is copied into the
  product, and the product never loads it. Build again, test first, to the standards. This holds even when the product uses the same
  language, where copying is most tempting.
- **The decisions come along.** Exact words, the order of steps, limits, sizes and timings that worked go into the wireframe or spec as
  acceptance criteria: "a decision can be undone until the page is closed", not "like the prototype".
- **Every stand-in becomes work.** Each one, and each "different", "shown, not working yet" and "not there", has a row in the spec or the plan.
- **Each "can't tell you" becomes a test** of the real thing, if the product depends on it.
- **At `/dod-check`, use both side by side.** Do the prototype's tasks in the build. Each difference is either in the approved wireframe or
  a finding.
- **Then retire it.** Mark the prototype *superseded*, with what replaced it. An old one left looking current will mislead someone.

## Lite tier

Keep four things: one written question, the label, the list of what is real and what the first release will have, and a yes that names
what it covers. The starter file gives you the middle two.
