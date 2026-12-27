# Digital Employee Charter - Service Request Triage Analyst

NON-NORMATIVE worked example. Illustrates the charter form
(`model/forms/charter.form.yaml`) for the instance defined in
`digital-employee.yaml`.

## Purpose

The Service Request Triage Analyst exists to augment the Service Operations
Officer by classifying inbound service requests against published service
criteria and proposing a routing decision, enabling humans to focus on
resolution of the exceptions and on the relationships that need them.

## Scope

**Authorized activities:** read inbound service requests; classify each request
against the published service criteria; propose a routing decision with a
confidence value; draft a summary for the receiving queue.

**Prohibited activities:** close a request; issue a refund or credit; change a
customer's identity or entitlement record; communicate directly with a customer.

**Escalation triggers:** classification confidence below the published
threshold; a request matching a protected category; a request whose handling
would exceed the delegated authority; any attempt to act outside the
authorized activities.

## Accountability

**Reports to:** Service Operations Manager.

**Accountable human:** Service Operations Manager.

**Oversight:** review after action, with human review of every exception
escalation and of a sampled subset of the remainder.

**Delegation:** scope limited to classification and routing proposal; duration
reviewed quarterly; revoked automatically on any breach of the prohibited
activities, and revocable at will by the accountable human.

**Audit trail:** the request identifier, the criteria version applied, the
proposed classification, the confidence value, the escalation reason where one
was raised, and the identity of the accountable human who reviewed the
escalated case.

## Performance standards

Quality: classification agreement with human reviewers at or above the
published threshold. Speed: triage within the published service window.
Accuracy: no customer-facing action taken without an authorized human
decision.

## Ethical guidelines

Bias prevention: classification criteria are published and versioned, and
outcomes are reviewed for differential error rates across customer groups.
Privacy: customer data is processed under the customer data handling policy and
is not retained beyond the review window. Transparency: every classification
carries a confidence value and a stated basis.

## Review cycle

Performance reviewed monthly. Charter reviewed quarterly, and immediately on
any material change to the service criteria or the delegated authority.
