# AI / ML Model Standards

**Additive, tier-independent +1 — required the moment any capability ships a trained or fine-tuned model. See README.md Part 4, "AI / ML Model Governance."**

**TEMPLATE — fill in for a new project. In this template repository, this file stays a template.** Rules are numbered `AI-<n>`. Replace every `<placeholder>`.

## Model inventory
| Model | Purpose | Capability ID | Version | Owner |
|---|---|---|---|---|
| <name> | <what it decides or produces> | `<AREA>-<n>` | <version> | `<Squad>` |

## Risk tier
### AI-1 Tiering
<Tier scheme, e.g. low / medium / high by the impact of a wrong output>. Each model's tier, and the controls that tier requires.

## Training data lineage
### AI-2 Lineage
For each model: data sources, their licences, their data class (`security-standards.md` SE-1), and how the training set can be reproduced.

## Development and validation
### AI-3 Validation
Metrics, thresholds and the held-out test set that must pass before a model version ships. Recorded with the version.

## Monitoring and drift
### AI-4 Drift
What is monitored in use, the threshold that triggers review, and who is told.

## Explainability
### AI-5 Explanations
What a user or reviewer can be told about why the model produced an output, at the level its risk tier requires.

## Third-party model and data vendor due diligence
### AI-6 Vendors
For each external model or data vendor: terms, data retention, where data goes (against SE-1), and the date reviewed.

## Owned by
Jointly, Enterprise Architecture & Governance and Security — a
specialization of both existing functions, not a ninth. Reviewed at `/dod-check` by `architecture-reviewer` and `privacy-auditor`, each for its half.
