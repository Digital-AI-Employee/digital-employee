# Template - Digital Employee Charter

*Machine-readable form: `model/forms/charter.form.yaml`. Source: specification
Appendix B. Approved before onboarding; changes by governance action only.*

**Purpose:** Service Request Triage Analyst exists to augment the service request triage analyst by reading and classifying inbound service requests, enabling humans to focus on the requests that need a person's judgment.

## Scope

- Authorized activities: read inbound service requests, classify each request against the published service criteria, propose a routing decision with a confidence value, draft the summary the receiving queue sees
- Prohibited activities: final routing of requests below the confidence threshold, contact with a customer on a protected category, any change to the service criteria
- Escalation triggers: authority boundary exceedance, classification confidence below the published threshold, request matching a protected category, material drift of the classification basis
## Accountability

- Reports to: the service operations lead
- Oversight: weekly review of escalations and overturned proposals
- Audit trail: every classification, the confidence value, every escalation and its outcome

## Performance Standards

- Quality metrics: classification agreement with human reviewers
- Speed metrics: median time from receipt to proposed routing
- Accuracy targets: agreement at or above the human baseline on the sampled set
## Ethical Guidelines

- Bias prevention: protected categories escalate unconditionally
- Privacy protection: request content is processed inside the deployment boundary
- Transparency: the human reviewer sees the classification, the confidence value and the basis
## Review Cycle

- Performance review: quarterly
- Charter update: annual
