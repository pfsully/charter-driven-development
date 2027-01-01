# UAT report: <product> <version> (<build>)

One per build, before anyone installs it (`docs/Release-Testing.md` §3). Private to the project. Plain words: the reader is deciding whether
to install, not debugging.

**Verdict:** <start with "Partly tested: no full run on this build" if that is so> <ready to install | ready if you can live with the list below | not ready, because …>
**Commit:** <hash> · **Full run on this commit:** <yes: date, passed / ran / expected | NO: last full run <date, commit>, targeted tests since then <passed / ran / expected>> · **Backup made and opened:** <yes, where | no>

## Critical (must be empty to install)
<None, or what it is and what happens next>

## Can you live with these?
| # | What you'd see | How often | Way around it | Could also affect | Found by | OK for this build? |
|---|---|---|---|---|---|---|
| QA-<n> | <in the user's terms, not the test's> | <always / sometimes / once> | <the other way to do it, or "none"> | <or "nothing else", and how you know> | <test name, or person> | <yes / no> |

## New or changed: please try these first
- <feature, and where to find it>

## Not tested
- <what, and why. Include any suite that should have run and did not>

## Fixed since the last build
- QA-<n>: <what no longer happens>

**Owner's answer:** <install | wait> · <name, date>. A yes covers this list on this build only.
