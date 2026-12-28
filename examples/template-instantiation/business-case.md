# Template - Digital Employee Business Case

*Machine-readable form: `model/forms/business-case.form.yaml`. Source:
specification Appendix C.*

## Executive Summary

- Opportunity statement: inbound triage consumes analyst capacity that the requests needing judgment do not use
- Proposed Digital Employee role: Service Request Triage Analyst, digital, working beside the human triage analyst
- Expected impact (quantified): the human analyst's time moves to escalations and customer conversations; cycle time to first routing falls
- Investment required: one delivery cycle plus the oversight pattern's running cost
- ROI timeline: payback expected inside the first operating year

## Current State Analysis

- Process description: requests arrive in one queue, are read, classified and routed by a human analyst
- Pain points (time, cost, quality, risk): reading and classifying is repetitive, backlogs form at volume peaks, and quality drifts under load
- Human capacity constraints: one analyst, fixed hours, no cover for peaks
- Opportunity cost: analyst hours spent on routine classification are hours not spent on the hard requests

## Future State Design

- Digital Employee role definition: classify against the published criteria and propose routing with a confidence value
- Human-Digital Employee workflow: the agent proposes, the human decides escalations and holds customer conversations
- Technology requirements: access to the request queue and the published service criteria, inside the deployment boundary
- Integration points: the request queue and the routing hand-off to the receiving queues

## Financial Analysis

- Development costs (one-time): criteria codification, integration, oversight pattern stand-up
- Operational costs (recurring): operation, monitoring, weekly oversight review
- Benefits:
  - Human time freed (hours x hourly rate): most of the analyst's reading and classifying hours
  - Quality improvement (error reduction x error cost): classification drift under load is removed by a constant reviewer
  - Speed improvement (cycle time reduction x time value): first routing at receipt rather than at analyst availability
  - Scale enablement (additional capacity x margin): volume peaks absorbed without hiring against peak
- ROI calculation (3-year NPV): positive on the freed-hours line alone at conservative rates
- Payback period: inside the first operating year

## Risk Assessment

- Technical risks and mitigations: classification basis drift; mitigated by drift triggers and weekly review
- Organizational risks and mitigations: analyst confidence in the agent's proposals; mitigated by transparency provisions
- Regulatory risks and mitigations: protected-category handling; mitigated by unconditional escalation
- Ethical risks and mitigations: silent automation of decisions that affect customers; mitigated by the charter's escalation triggers

## Implementation Plan

- Phases and timeline: criteria codification, shadow operation, supervised operation, then operating
- Resource requirements: the service operations lead for oversight, the analyst for reviews
- Success metrics: the KPI dashboard for this instance
- Governance structure: the service operations lead owns the charter; changes by governance action only

## Recommendation

- Go/no-go decision request: proceed to shadow operation
- Next steps if approved: codify the service criteria and stand up the oversight pattern
