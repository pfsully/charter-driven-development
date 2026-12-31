# Release Testing: UAT and Production

A build can go to two very different places, and "is it ready?" means something different in each:

- **UAT (user acceptance testing):** the owner, or a few invited testers, use the build for real to find what automation can't.
- **Production:** the build goes to users who didn't agree to test anything.

Hold both to the production bar and the owner waits days to try a feature because a label is cut off somewhere else. Hold both to the
UAT bar and users get the bugs. So there are two bars, and the difference between them is written down.

No test is removed, skipped or loosened for either one. A red test stays red, with its finding open. What changes is **who may decide to
go ahead with it, and when**.

## 1. Two releases, two bars

| | UAT release | Production release |
|---|---|---|
| **Question it answers** | Is it safe and useful to try? | Is it good enough for someone who never agreed to test? |
| **Who gets it** | The owner and named testers | Every user |
| **Tests run** | The full suites, on that exact build | The full suites, on that exact build, plus §5 |
| **Critical findings** | None | None |
| **Live-with-it findings** | Allowed, listed in a report, accepted by the owner for this build | Fixed, or accepted by the owner in writing for this release |
| **Failing tests** | Allowed only if the finding behind each is live-with-it | None |
| **Data at risk** | Testers' own data, backed up first | Everyone's, so upgrades and the way back are rehearsed |
| **Who says go** | The owner, after reading the UAT report | The owner, after the eight signatures and the release sign-off |

## 2. Critical, or live with it?

Every open finding and every failing test is put on one side of the line before a build goes anywhere.

| Critical: no release of either kind | Live with it: fine for UAT |
|---|---|
| Lost, changed or exposed user data or settings | Text that overlaps or is cut off but can still be read and used |
| A crash, a freeze, or a build that won't start | Wrong wording, picture or color |
| Anything that could hurt someone or damage their equipment | Something awkward that has another way to do it |
| The product's core job fails, or can't be relied on: `<the 3 to 5 things users come for>` | A rare glitch in a side feature that clears by itself |
| The user is stuck, with no way back to what they were doing | A test that fails although the feature works by hand (see below) |
| A security, privacy, payment or legal fault | A missing extra that nothing else depends on |

Write the project's own examples into `qa-verification-standards.md` **before** the first UAT build. Agreed in advance, the line is a rule.
Drawn on release day, it's an argument.

- **Unexplained is critical.** Nobody can say they'll live with a failure nobody understands. It moves only when its cause, or at least
  its full effect on the user, is known.
- **"The test fails but it works by hand" needs proof:** the same build, the same steps, several tries, on the real target device. If it
  only fails sometimes, it's unexplained.
- **Small things add up.** Several live-with-it findings on one core task are judged together, and may be critical together.
- **When it fits both sides, it's critical.** The owner can move a finding to live-with-it after reading what it does. Data loss, security,
  privacy and safety never move.

This is not the priority. [QA Triage](QA-Triage-Protocol.md)'s P0, P1 and P2 say **when** a finding is fixed; this says **whether a build
can go out with it**. Every P0 is critical. A P1 can be either.

## 3. Before a UAT release

1. **One known build.** The version and build number can be read inside the product, and match a commit.
2. **The full suites ran on that commit.** Results from an earlier build don't count for this one.
3. **No critical findings.**
4. **A way back.** Testers' data is backed up, and the backup has been opened, before anything is installed over it.
5. **The report is written** from [`templates/UAT_REPORT.md`](../templates/UAT_REPORT.md) and the owner has said yes to this build.

The report is for deciding, so it's in the user's terms. For each failure: what you'd see, how often, how to get around it, what else it
could affect, and the test that found it. "Test 214 failed" is no use to anyone choosing whether to install. It also lists what wasn't
tested, because a gap looks like a pass if nobody mentions it.

A yes covers the findings in that report, on that build. A new failure, or an old one that got worse, is a new question.

## 4. During UAT

Automation repeats what someone thought of. People find the rest, so spend their time there and not on rerunning scripts:

- **Real use:** the real setup, equipment, place and data, for as long as a real session lasts.
- **Interruptions:** a call, a lost connection, a flat battery, a cable pulled out, switching away and back.
- **Judgment:** is it clear, does it feel right, would you trust it when it matters? "I couldn't find it" is a finding, not a user error.
- **New and changed features first,** then a wander through everything else.

Noting a problem should take one line: what you did, what happened, what you expected. Whoever runs the build adds the build number, sorts
it by §2 and QA Triage, and tells the tester which side of the line it landed on.

- **A bug found by hand gets an automated test** that fails without the fix, so nobody has to find it twice.
- **A critical finding stops UAT on that build.** Testers are told at once, and what to do until the next one.
- **Fixes go out as a new build** with its own report. A build is never changed under the testers.

**UAT is finished when** every new feature has been used for real at least once, no critical finding is open, and `<N>` days of real use
have brought no new one. Set the number in the plan. The date arriving isn't on the list.

## 5. Before a production release

Freeze the candidate: from here only fixes go in, and any fix makes a new candidate that starts this list again.

1. **Every suite passes, with nothing excepted.** A failure accepted during UAT is now fixed. If the test was wrong, the test is corrected
   to match the spec, with the reason written down (QA-4).
2. **Every live-with-it finding is closed or accepted.** Accepted means the owner said yes to that finding for this release, it has a
   place in the plan, and users are told if they'd notice.
3. **The launch-gate persona's suite passes** on real target hardware (`testing-personas.md`).
4. **First use works for a stranger:** a clean install on a device that has never had the product, with no developer settings, test
   accounts or unlocked features.
5. **Upgrading works for everyone else:** from the last public version, with realistic data, and nothing lost. A first release tests
   upgrading from the last UAT build.
6. **What only production has:** real accounts, payments and refunds, permission prompts, signing, store rules, legal and privacy text.
7. **The product matches its description.** Every feature named on the store page or website is in this build and works.
8. **A way to stop, and a way back:** how to halt the rollout, turn a feature off or ship a fix, rehearsed once. Where installed versions
   can't be recalled, say so and release to a small group first.
9. **The eight signatures** are on this commit (`/dod-check`), and the owner signs
   [`templates/RELEASE_SIGNOFF.md`](../templates/RELEASE_SIGNOFF.md).

What users get is the build that was signed, not a rebuild of it.

## 6. After a production release

- **Release in stages** where the platform allows it, and name who watches crashes, reviews and support messages, and for how long.
- **A critical finding halts the rollout** first and is investigated second.
- **An urgent fix is small, not exempt.** It carries only the fix and its test. The full suites still run, and the sign-off says what
  changed since the last release.
- **Every escaped bug gets one question:** which step above should have caught it? Change that step.

## Lite tier

One person can be builder, tester and owner. Keep three things: the critical list written in advance, a five-line report before each UAT
build, and a clean install plus an upgrade before each production release.
