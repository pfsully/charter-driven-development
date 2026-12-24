# Infrastructure & Cloud Operations Standards

**TEMPLATE — fill in per README.md Part 4, §8. In this template repository, this file stays a template.**

Rules are numbered `IO-<n>`. Replace every `<placeholder>`.

## Cost ceiling
(The system's TCO target — "this should not cost more than $X/month" —
as a real, named constraint, traded off explicitly against the
performance and scale targets below, not discovered from a surprised
cloud bill after launch.)

### IO-1 The ceiling
This system costs no more than <$X> a month in total. Any change that adds a running cost names it, and the new total, at `/spec-check`.

| Item | Monthly cost | Approved |
|---|---|---|
| <service> | <$> | <date, by whom> |

### IO-2 Dependencies
Each new third-party dependency is pinned, its licence acceptable (<allowed licences>), and recorded here.

### IO-3 What doesn't go in version control
Files over <size>, generated output and secrets stay out of the repository. <How large assets are fetched instead.>

## Deployment and scaling
(How the system deploys, and how it scales under real load —
horizontal/vertical, autoscaling triggers, capacity limits.)

### IO-4 Deployment
<How a release is built, where it deploys, who approves it>. Steps are in `Build-Runbook.md` / `runbooks/`.

### IO-5 Capacity
<Expected load, limits, and what triggers scaling>.

## Reliability and uptime
(The uptime commitment this system is actually held to, and the
SRE/on-call practices that back it.)

### IO-6 Commitment
<Uptime target, or "runs on the user's device; no service commitment">. Backups: <what, where, how often, how restored>.

## Infrastructure-as-code review
(Infrastructure code — Terraform, Pulumi, or equivalent — is reviewed
under this function specifically, not folded silently into
Engineering's own pull requests as an implementation detail nobody
with cost or capacity accountability ever looks at.)

### IO-7 Reviewed here
Every change under `<infra folder>` is reviewed against this file by `privacy-auditor` (signature 8), with its plan or dry-run output as evidence.

## Owned by
Infrastructure / Cloud Operations (or: the founder/lead, wearing this
hat). Reviewed every [cadence]. Any change to the cost ceiling,
deployment topology, or uptime commitment requires this function's
sign-off. Signed in the Definition of Done by `privacy-auditor` (signature 8).
