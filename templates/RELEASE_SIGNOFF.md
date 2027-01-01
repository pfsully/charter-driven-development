# Production release sign-off: <product> <version> (<build>)

One per release candidate (`docs/Release-Testing.md` §5). Any change to the candidate starts a new one. Each line needs evidence: a command
and its result, a recording, or a name and date. "Not checked" is honest, and it isn't a pass.

**Commit:** <hash> · **Frozen:** <date> · **UAT:** <first build to last build, days of real use, days since the last critical finding>

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Every suite passes on this commit, nothing excepted | <pass / fail / not checked> | <passed / ran / expected, per suite> |
| 2 | No critical finding is open | | |
| 3 | Every other open finding is accepted below | | |
| 4 | Launch-gate persona's suite passes on real hardware | | <device, OS version> |
| 5 | Clean install on a device that never had the product | | |
| 6 | Upgrade from <last public version> with realistic data, nothing lost | | |
| 7 | Real accounts, payments, refunds and permission prompts | | |
| 8 | Store, legal and privacy text matches this build | | |
| 9 | Every advertised feature is in this build and works | | |
| 10 | Rollout can be halted, and the way back was rehearsed | | |
| 11 | Eight Definition of Done signatures on this commit | | <link to the sheet> |

## Shipping with these
| Finding | What users would notice | Told to users? | Planned for | Owner's yes |
|---|---|---|---|---|
| QA-<n> | | <release notes / help page / not noticeable> | <step or version> | <name, date> |

## After release
**Rollout:** <stages> · **Watching:** <who, what, until when> · **Halt if:** <measurable limit>

**Owner:** <release | don't release, because …> · <name, date>
