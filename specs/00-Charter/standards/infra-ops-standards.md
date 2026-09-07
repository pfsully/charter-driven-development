# Infrastructure & Cloud Operations Standards

## Cost ceiling
(The system's TCO target — "this should not cost more than $X/month" —
as a real, named constraint, traded off explicitly against the
performance and scale targets below, not discovered from a surprised
cloud bill after launch.)

## Deployment and scaling
(How the system deploys, and how it scales under real load —
horizontal/vertical, autoscaling triggers, capacity limits.)

## Reliability and uptime
(The uptime commitment this system is actually held to, and the
SRE/on-call practices that back it.)

## Infrastructure-as-code review
(Infrastructure code — Terraform, Pulumi, or equivalent — is reviewed
under this function specifically, not folded silently into
Engineering's own pull requests as an implementation detail nobody
with cost or capacity accountability ever looks at.)

## Owned by
Infrastructure / Cloud Operations (or: the founder/lead, wearing this
hat). Reviewed every [cadence]. Any change to the cost ceiling,
deployment topology, or uptime commitment requires this function's
sign-off.
