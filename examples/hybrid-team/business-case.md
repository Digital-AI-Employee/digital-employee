# Digital Employee Business Case - Service Request Triage Analyst

NON-NORMATIVE worked example. Illustrates the business case form
(`model/forms/business-case.form.yaml`).

## Executive summary

- **Opportunity:** inbound service requests are triaged manually, so routing
  decisions wait on human attention even when the request is routine.
- **Proposed role:** Service Request Triage Analyst.
- **Expected impact:** routine requests routed without waiting on human
  attention; exception handling concentrated on the requests that need human
  judgement. The magnitude is to be established by the pilot, not asserted here.
- **Investment required:** configuration and integration effort, plus the
  review overhead that the oversight pattern requires.
- **ROI timeline:** to be established by the pilot, not asserted here.

## Current state analysis

Intake is manual: a person reads each request, identifies its category, and
routes it. The delay is not in the classification itself but in the wait for
human attention. The opportunity cost is the queue time on routine requests.

## Future state design

The instance classifies and proposes; a human confirms exceptions and reviews a
sample. The workflow explicitly separates the two, so that authority never
passes to the instance implicitly.

## Financial analysis

- Development costs, one time: configuration, integration, and the criteria
  encoding.
- Operational costs, recurring: run cost, plus the human review overhead the
  oversight pattern requires. The review overhead is a cost of the governance
  model, not an exception to it.
- Benefit, human time freed: on routine requests, the wait for human attention.
- Benefit, quality improvement: fewer mis-routings, subject to what the pilot
  measures.
- Benefit, scale enablement: capacity to absorb request volume growth without
  a linear increase in headcount.
- ROI, net present value over three years: to be computed from measured pilot
  inputs, not from estimates.
- Payback period: to be computed from measured pilot inputs.

## Risk assessment

- **Technical:** misclassification, and drift as the service criteria change.
- **Organizational:** the human reviewers may become dependent on the instance's
  proposals without checking them.
- **Regulatory:** automated classification of customer requests may fall within
  regulated decisioning in some jurisdictions.
- **Ethical:** differential error rates across customer groups.

## Implementation plan

Phases: a bounded pilot on one request category, with human confirmation of
every decision; then review after action; then sampled review; then the
standard exception triggers. Success metrics are the DECU and HPI measures the
pilot produces, not targets set in advance. Governance structure is the
charter, the oversight pattern and the accountable human.

## Recommendation

Pending the pilot.
