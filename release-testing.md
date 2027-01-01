---
layout: default
title: Release Testing
permalink: /release-testing.html
---

# Release testing: UAT and production

A test build for people who agreed to test isn't the same as a release to people who didn't. Charter-Driven Development gives each one its own bar, written down before release day.

No test is removed or loosened for either, and a build that hasn't had a full run says so. What changes is who may decide to go ahead with a known problem, and when.

## Two releases, two bars

| | UAT release | Production release |
|---|---|---|
| **The question** | Is it safe and useful to try? | Is it good enough for someone who never agreed to test? |
| **Who gets it** | The owner and invited testers | Every user |
| **Tests run** | The last full run, plus tests for everything changed since | Every test, on that exact build |
| **Critical problems** | None | None |
| **Smaller problems** | Listed in plain words, accepted by the owner for this build | Fixed, or accepted in writing for this release |
| **Failing tests** | Only when the problem behind each is a small one | None |
| **Who says go** | The owner, after reading the UAT report | The owner, after all eight functions sign |

## Critical, or can you live with it?

| Critical: nothing ships | Live with it: fine for UAT |
|---|---|
| Lost, changed or exposed data | Text that overlaps but can still be used |
| A crash, a freeze, or a user who is stuck | Wrong wording, picture or color |
| The product's core job fails | Something awkward that has another way to do it |
| A safety, security, privacy or payment fault | A test that fails although the feature is shown to work by hand |

A failure nobody can explain counts as critical until somebody can.

## What to run, and when

Testing only new code misses the old feature it broke. Testing everything after every change costs hours. So do each at the right time.

| When | What runs |
|---|---|
| **Every change** | Tests for what changed and what depends on it, plus a quick check that the product starts, does its core job and saves |
| **A critical area, such as saved data** | That area's complete set, every time |
| **Shared code, or unclear reach** | Everything |
| **Once a night** | Everything |
| **Before production** | Everything, on the exact build |

Once a product settles and full runs stop finding surprises, one per release may be enough.

**Not run is not passed.** Every report shows how many tests ran beside how many should have. A suite that silently stopped is a failure of the run, not a pass.

## How a build moves

1. **Test it.** Changes get targeted tests as they are made, and the full suites run nightly and before production.
2. **Report it.** Each failure is described as the user would see it, with how often it happens and the way around it. If the build hasn't had a full run, the report says so first.
3. **Decide.** The owner says yes or no to that list, for that build only.
4. **Use it for real.** People spend their time on what automation can't judge: real conditions, interruptions, and whether it makes sense.
5. **Feed it back.** Every bug found by hand gets an automated test, so nobody has to find it twice.
6. **Freeze and sign.** The production candidate passes everything, including a clean install and an upgrade with realistic data.
7. **Release in stages, and watch.** A critical problem halts the rollout first and is investigated second.

## Use it

- [The full protocol](https://github.com/pfsully/charter-driven-development/blob/main/docs/Release-Testing.md)
- [UAT report template](https://github.com/pfsully/charter-driven-development/blob/main/templates/UAT_REPORT.md)
- [Production sign-off template](https://github.com/pfsully/charter-driven-development/blob/main/templates/RELEASE_SIGNOFF.md)

[&laquo; Back to Home](index.html)
