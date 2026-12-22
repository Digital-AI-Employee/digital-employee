# Machine Assets Task Register - Digital Employee Concept Repository

This register identifies the tasks that lead from the normative text of the
specification to machine assets: artefacts that software can parse, validate,
or execute. It is the bridge between the concept as written and the concept as
an operable discipline.

Two classes are tracked:

- **Normative machine assets (MA-N)**: machine-readable statements of the rules
  of the concept itself. They let a tool check whether a Digital Employee
  instance, a charter, or a relationship claim conforms.
- **Automation machine assets (MA-A)**: executable assets that operate the
  discipline: pipelines, calculators, generators, validators.

Every task carries an identifier, its source in the specification, the asset it
produces, and a status. Status values: `identified`, `specified`, `built`,
`verified`.

## Normative tasks (MA-N)

| ID | Task | Source (spec) | Machine asset | Status |
|---|---|---|---|---|
| MA-N-001 | Digital Employee instance schema | S3 (hallmarks), Appendix A/B | `model/schemas/digital-employee.schema.json` (seed present) | specified |
| MA-N-002 | Charter form schema | S2.4, Appendix C | `model/forms/charter.form.yaml` (seed present) | specified |
| MA-N-003 | Business case form schema | S2.4, S10, Appendix B | `model/forms/business-case.form.yaml` (seed present) | specified |
| MA-N-004 | KPI dashboard form schema | S2.4, S7.4 | `model/forms/kpi-dashboard.form.yaml` (seed present) | specified |
| MA-N-005 | DNA test as decision table | S3.2 | `model/dna-test.yaml`: the six hallmarks as a machine-evaluable predicate set | identified |
| MA-N-006 | Metamodel conformance mapping | S3, model extension | Conformance report of `de:DigitalEmployee` against `dea:Actor` and OpenDEA core constraints | identified |
| MA-N-007 | Relationship integrity rules | S3.1, model relationships | Rule set: every `requires`/`performs`/`supports`/`measured_by` target resolves in the referenced OpenDEA catalog or is marked `unverified` | identified |
| MA-N-008 | Role taxonomy conformance | S3.4, Appendix A | Validation of the catalog seed against the taxonomy ladder (Function -> Role Group -> Role -> Job Title -> Job Position) | identified |
| MA-N-009 | DECU/HPI/OQ metric definitions | S7, S8.2 | `model/metrics.yaml`: formulae, inputs, units, and guardrails as data | identified |
| MA-N-010 | RBAC and supervision rule set | S5.10, S9.2 | Machine-readable policy statements for autonomy boundaries and escalation triggers | identified |
| MA-N-011 | Legal liability mapping | S9.1 | Liability matrix (Fig 6.0) as structured data: failure mode x actor x liability type | identified |
| MA-N-012 | Language rules linter config | governance/ | Automated D-004 and embargo check runnable in CI | identified |

## Automation tasks (MA-A)

| ID | Task | Source (spec) | Machine asset | Status |
|---|---|---|---|---|
| MA-A-001 | Specification ingestion pipeline | All sections | Parser that emits entity and relationship instances from specification prose into `catalog/` | identified |
| MA-A-002 | DECU calculator | S7.1, S8.2 | Executable: agent-hour equivalents, throughput, automation potential, hourly rate -> DECU | identified |
| MA-A-003 | Hybrid requisition generator | S8.4 | Tool that emits a requisition instance (Fig 5.1 fields) from a role and task list | identified |
| MA-A-004 | KPI dashboard generator | S7.4 | Generator producing a dashboard definition from a Digital Employee instance | identified |
| MA-A-005 | Repository validators (CI) | governance/, schemas | CI workflow: schema validation, D-004 lint, embargo lint, relationship resolution | identified |
| MA-A-006 | Documentation pipeline | All sections | Build that publishes the specification, model, and catalog as a static site | identified |
| MA-A-007 | Template instantiator | templates/ | CLI that instantiates charter, business case, and KPI dashboard templates with validation | identified |
| MA-A-008 | Business case modeller | S10 | FTE vs DECU cost model with CapEx/OpEx treatment per the accounting paradigms of S10 | identified |

## Operating rule

When a task in this register is executed, its product is committed to this
repository and the status column is updated in the same change. The register is
the queue; the board or thread that drives the work references task IDs, not
prose summaries.
