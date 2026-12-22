# Specification - Appendix C: The Digital Employee Charter

The charter is the constituting document of a Digital Employee instance. It is
approved before creation (the Hire stage, section 4) and changes only by
governance action. Fields:

1. **Identity:** instance id, name, role (taxonomy reference, Appendix A),
   digital identity reference (OpenDEA `dea-catalog-digital-identities`).
2. **Mission:** the single-sentence purpose, granted by the accountable
   manager (hallmark 2).
3. **Responsibilities:** the task portfolio owned by the instance.
4. **Required skills:** references into the OpenDEA skills catalog.
5. **Performance metrics:** the KPI set (from the role, Appendix A) and
   targets.
6. **Reporting lines:** the accountable human owner (hallmark 4) and the
   organizational unit.
7. **Autonomy boundaries:** policies, permissions, spend limits, and the
   actions that always require human approval (hallmark 3).
8. **Escalation triggers:** conditions under which the instance stops and
   hands to a human.
9. **System access:** enterprise systems and permission scopes (hallmark 6),
   tied to the governed identity.
10. **Compliance:** privacy impact assessment reference, IP treatment of
    outputs (section 9.3), applicable regulatory class (section 9.5).
11. **Lifecycle:** stage and state history (section 4).

Machine-readable form: `model/forms/charter.form.yaml`. Document template:
`templates/digital-employee-charter-template.md`.
