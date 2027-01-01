---
layout: default
title: Working Prototypes
permalink: /working-prototypes.html
---

# Working prototypes: use the design before it's built

A wireframe says what is on a screen. A picture says what it looks like. Neither says whether someone can finish the job without help. A working prototype does: it's a small, throwaway version of one part of a design that really does its job, with made-up data, before any product code is written.

[Try the example: a small web app](templates/working-prototype.html){: .btn }

## Words, a picture, or a prototype?

| | Settles | Use it |
|---|---|---|
| **Wireframe** | What is on the screen, and what each control does | For every new screen |
| **Picture** | Look, style and proportion | When the look matters |
| **Working prototype** | Whether the job can be done, and what doing it is like | When someone has to use it to judge it |

Each prototype answers one question, written down first.

## Any kind of software

| You're building | Prototype it as |
|---|---|
| **A web app** | One page in the browser, with its data inside it |
| **A PC app** | A web page for layout and flow, or a small throwaway desktop app for menus, files and windows |
| **A phone or tablet app** | A web page on the real device, or a throwaway app for sensors and delay |
| **A service or API** | Canned answers, including errors and slow ones, for the first caller to use |
| **A command-line tool** | A script that takes the real commands and changes nothing |

## It has to say what it is

A good prototype is easily taken for the product, and its extras for promises. So every prototype:

- **carries a label** that is always in view: a prototype, not the product, and where it runs;
- **opens as the first release,** with a switch to see the later version;
- **lists every part:** whether it works as designed or is a stand-in, and whether the first release will have it;
- **admits what it can't show,** such as real speed, sign-in or security.

For web pages, a small script checks that the controls written into the page are all on the list.

## How it goes

1. **Ask one question.** "Can a manager clear the morning's requests without opening each one?"
2. **Make that one task work** from start to finish, with made-up data, including empty, failed and very full.
3. **Try it where it will be used,** with tasks and no explanation. Where someone hesitates is the finding.
4. **Change it and try again.** Each round gets a number.
5. **Say yes to that number,** in words that name what the yes covers. Trying it isn't approving it.
6. **Build from the wireframe,** updated to match. The prototype's code is thrown away, and the decisions are kept.
7. **Use both side by side** before calling it done, then retire the prototype.

## Use it

- [The full protocol](https://github.com/pfsully/charter-driven-development/blob/main/docs/Working-Prototypes.md)
- [The starter prototype, to copy](https://github.com/pfsully/charter-driven-development/blob/main/templates/working-prototype.html)
- [Review notes template](https://github.com/pfsully/charter-driven-development/blob/main/templates/PROTOTYPE_REVIEW.md)

[&laquo; Back to Home](index.html)
