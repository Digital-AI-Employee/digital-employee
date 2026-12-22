# Specification - Section 7: Digital Employee Metrics

Three metrics measure the digital workforce and its effect on the enterprise:
DECU, HPI, and OQ.

## 7.1 DECU - Digital Employee Capacity Unit

DECU measures the work capacity delivered by digital employees in equivalent
human work hours. It answers: how much human-equivalent work does the digital
workforce perform?

The framework (detailed in section 8.2) combines agent-hour equivalents, task
throughput, automation potential, and hourly rates into a single capacity
figure that can be compared with, and planned alongside, FTE capacity.

Benefits: a common unit for workforce planning across human and digital labor;
a basis for capacity optimization; a defensible basis for investment
justification. Challenges: task comparability, quality adjustment, and the
binary trap of measuring only fully automated tasks (section 8.2).

## 7.2 HPI - Human Potential Index

HPI measures the extent to which the human workforce is liberated for
higher-order work. Dimensions:

- **Cognitive:** time reallocated from routine processing to analysis,
  judgement, and creativity.
- **Social:** time reallocated to collaboration, negotiation, and relationship
  work.
- **Emotional:** time reallocated to empathy-driven, trust-building work that
  machines do not perform.

Measurement combines time-use analysis (before/after automation), task-mix
analysis (share of human hours in higher-order categories), and qualitative
assessment (engagement, satisfaction).

## 7.3 OQ - Organizational Quotient

OQ measures the organization's ability to integrate, govern, and scale a
hybrid workforce. Dimensions:

- **Structural alignment:** roles, reporting lines, and governance bodies for
  the digital workforce exist and function (section 5).
- **Cultural alignment:** awareness, trust, and effective human-AI
  collaboration (section 5.2).
- **Leadership alignment:** vision, sponsorship, and accountability at the top
  (section 5.5).

Measurement: periodic assessment against a maturity scale per dimension,
aggregated into a single quotient; a board-level metric in the Layer 3
operating model (section 3.5).

## 7.4 The KPI dashboard

Each Digital Employee instance carries a KPI dashboard form (Appendix B,
`model/forms/kpi-dashboard.form.yaml`) recording: performance KPIs (from the
role, Appendix A), capacity (DECU contribution), reliability (uptime, error
rate), compliance (policy violations, escalations), and quality (output review
scores). The dashboard is the management instrument of the Operate stage
(section 4) and feeds HPI and OQ.
