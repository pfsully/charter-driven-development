# 5-minute device smoke pass: <milestone>

Run on a real device, with the build for this milestone, after each UI milestone (see `docs/Process-Efficiencies.md` §4). Each
line should take well under a minute. Anything wrong goes into the QA backlog with its priority.

1. The app opens on its first screen with the user's existing data intact.
2. The main task of the milestone works end to end: <the one flow this milestone is about>.
3. Every screen changed in this milestone opens, rotates (where it can) and closes, with nothing clipped or overlapping.
4. Text at the largest accessibility size still fits, and every control can still be reached.
5. The physical inputs the app depends on do what their settings say: <buttons, controllers, peripherals>.
6. Editing a bundled sample or template offers a copy first, and backing out leaves the user's data unchanged.
7. Turning off the network changes nothing the app promises to do offline.

Device and OS: <model, version> · Build: <identifier> · Run by: <name> · Date: <date>
