# QA / Verification Standards

**TEMPLATE — fill in per README.md Part 4, §7. In this template repository, this file stays a template.**

Rules are numbered `QA-<n>`. Replace every `<placeholder>`.

## Acceptance criteria format
(How acceptance criteria are written so they're checkable — ideally
by an automated or AI-assisted process, not just eyeballed.)

### QA-1 Evidence, not opinion
"Done" means a command was run and its output says so. A report gives the command, the result and the numbers, and says what was **not** checked. Never "should work".

### QA-2 The bar
| What | Limit | Proved by |
|---|---|---|
| Warnings | 0, in every build configuration | Clean build with warnings as errors |
| Tests | All pass | `<test command>` |
| <e.g. latency, coverage, error rate> | <limit> | <test or tool> |

Acceptance criteria are written as in `business-capability-standards.md` (BC-5), each with its limit from this table.

## Required evidence per change
(e.g., a before/after data diff for migrations, a passing test suite,
a screenshot or recording for UI changes.)

### QA-3 What each change proves
| Kind of change | Evidence |
|---|---|
| Any code | Module tests and a zero-warning build from the commit being signed, and a full run that includes it |
| Bug fix | A test that fails without the fix |
| Screen | Each of the four states shown (screenshot or recording), matched to its wireframe. If a working prototype was approved, its tasks done in the build, and each difference explained |
| Data migration | Before/after data diff, and a test that reads the old format |
| Infrastructure | <plan output / dry run> |

### QA-4 Tests are never bent
Never weaken, skip or delete a test, or loosen a tolerance, to make it pass. If a test's expectation is wrong, say why and fix it to what the spec says. A test that failed once and then passed gets a cause, not a rerun.

### QA-5 Levels of verification
1. **Every change:** the owning squad's module tests, the tests of whatever depends on it, and a quick smoke check. A critical area (QA-8) runs its complete set; shared code runs the full suite.
2. **Before a commit is called done:** a full run that includes it, and clean builds. One nightly run can cover a batch.
3. **Before a phase is done:** <slow, end-to-end or performance suites>.
4. **Before a UAT release:** a full run, or level 1 for everything merged since the last full run with the report saying so, no critical finding, and the owner's yes to the UAT report.
5. **Before a production release:** everything passes, <the owner's own check on real devices or environments>, and the release sign-off.

Levels 4 and 5, and the schedule for full runs, follow `docs/Release-Testing.md` (§7). Every report gives the number of tests that ran beside the number expected: not run is never reported as passed.

### QA-6 Sharing one machine
Suites that need exclusive resources (<devices, ports, simulators, screens>) run one at a time, by one agent alone, at the end.

### QA-8 What is critical here
Agreed before the first UAT build (`docs/Release-Testing.md` §2). A critical finding blocks both kinds of release.
- **Always critical:** lost, changed or exposed data; a crash or freeze; a safety, security, privacy, payment or legal fault; a user left stuck; anything unexplained.
- **Critical in this product:** <the 3 to 5 things users come for, each with its measurable limit>
- **Critical areas, complete set on every change:** <for example saved data, payments, the core job> with <the command that runs each set>
- **Can wait during UAT:** <examples from this product>
- **UAT ends after:** <N> days of real use with no new critical finding.

## Testing personas
(Which personas in `specs/05-Test-Data-Strategy/testing-personas.md`
have suites, which one is the launch gate, and on what real hardware
its suite runs before a release.)

## Verification of AI-assisted work, specifically
(What extra scrutiny applies before Claude-generated code or
Claude-extracted specs are trusted — a second independent pass, a
subagent audit.)

### QA-7 Claude's own work
Whoever wrote it doesn't sign for it: `/dod-check` uses four reviewers that start fresh. Every claim in a report is read against a command's output. Optional cross-model verification (`docs/Cross-Model-Verification.md`) reinforces this, and never replaces it.

## Owned by
QA/Verification (or: the founder/lead, wearing this hat). Reviewed
every [cadence]. Any change to what counts as "done" requires this
signature, since the Definition of Done is built from this file. Signed in the Definition of Done by `qa-verifier` (signature 7).
