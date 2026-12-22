# Specification - Appendix B: Templates

The concept is operated through forms (section 2.4). This appendix defines the
two principal templates; machine-readable form definitions live in
`model/forms/`, instantiable documents in `templates/`.

## B.1 Digital Employee Template (Charter)

The charter captures one Digital Employee instance: identity, mission,
responsibilities, required skills, performance metrics, reporting lines,
autonomy boundaries, escalation triggers, system access, and lifecycle state.
Full structure in Appendix C; form definition:
`model/forms/charter.form.yaml`; document template:
`templates/digital-employee-charter-template.md`.

## B.2 Business Case Template

Captures: the need (task portfolio and baseline FTE cost), the proposed
solution (roles, instances, DECU contribution), costs (build vs operate,
CapEx/OpEx treatment per section 10.2), benefits (capacity, quality, speed;
HPI effect), risks (per Appendix A risk classes plus legal per section 9), and
the recommendation. Form definition: `model/forms/business-case.form.yaml`;
document template: `templates/business-case-template.md`.

## B.3 KPI Dashboard Template

Per-instance dashboard: performance KPIs from the role (Appendix A), DECU
contribution, reliability, compliance, and quality (section 7.4). Form
definition: `model/forms/kpi-dashboard.form.yaml`; document template:
`templates/kpi-dashboard-template.md`.
