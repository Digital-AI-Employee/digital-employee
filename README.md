# The Digital Employee

**An authoritative definition, specification, model, catalog, and template set
for AI agents as demotic extensions of the classic human employee.**

This repository is the seed for researching, postulating, designing, and
advancing the Digital Employee concept. It carries the distilled seminal paper
("Digital / AI Employee v1.0.0", 2026) as its specification, and expresses the
concept as machine assets aligned with [OpenDEA](https://github.com/OpenDEA):
business capabilities, business processes, skills, roles, actors, metrics,
stakeholders, organizational units, and digital identities are referenced from
the OpenDEA catalogs rather than duplicated here.

## The Definition (authoritative)

> **An AI-enabled, organizationally integrated non-human agent with sustained
> operational identity, governed role clarity, and auditable decision rights
> that augments and extends human employee capability while maintaining
> transparent accountability within enterprise governance frameworks.**

Source of record:
[`docs/specification/specification-section-04-defining-digital-employee.md`](docs/specification/specification-section-04-defining-digital-employee.md).
The Definition changes only by change request (see `change-requests/`).

![Figure 3.1 - The Digital Employee mental framing](assets/figures/figure-3-1-digital-employee-mental-framing.png)

### The six hallmarks

A concept qualifies as a Digital Employee only if it satisfies all six
criteria; there is no partial credit.

1. **Role-Based Task Ownership**
2. **Bounded Autonomy**
3. **Persistent Org Identity**
4. **Collaborative Capability**
5. **Lifecycle Governance**
6. **Auditability & Compliance**

> If you cannot "fire" your AI tool for poor performance, it is not a Digital
> Employee. Firing implies a role, accountability, and a lifecycle predicated on
> goal ownership with organizational performance obligations.

The pass/fail matrix (Table 2.1, the "DNA test") that separates a Digital
Employee from an AI Agent, ChatBot, CoPilot, Autonomous Agent, RPABot, and
Virtual Assistant is machine-readable in
[`model/dna-test.yaml`](model/dna-test.yaml).

## The measurement model

| Metric | Meaning | Formula |
|---|---|---|
| **DECU** (Digital Employee Capacity Unit) | Productive equivalent of one human hour at specified task complexity | Base Agent Hours x Task Complexity Factor x Quality Adjustment x Integration Coefficient |
| **HPI** (Hybrid Productivity Index) | Combined human-digital team output | (Human Output Score x Digital Output Score x Synergy Factor) / (Human Hours + DECU Equivalent) |
| **OQ** (Orchestration Quotient) | Human effectiveness in directing Digital Employees | Five dimensions: Goal Clarity, Delegation Precision, Feedback Quality, Escalation Judgment, Integration Skill |

Machine-readable definitions: [`model/metrics.yaml`](model/metrics.yaml).
Calculator: [`scripts/decu.py`](scripts/decu.py).

## Repository map

```
docs/specification/         Distilled paper: sections 1-13 + appendices A-D
docs/machine-assets-task-register.md   Tasks leading to machine assets (MA-N normative, MA-A automation)
model/digital-employee.yaml            de:DigitalEmployee (specializes dea:Actor)
model/dna-test.yaml                    Table 2.1 as an evaluable decision table
model/metrics.yaml                     DECU, HPI, OQ definitions as data
model/schemas/                         JSON Schema for Digital Employee instances
model/forms/                           Charter, business case, KPI dashboard form definitions
catalog/entities/v1-alpha/             Appendix A role categories as entity instances
templates/                             Charter, business case, KPI dashboard document templates
assets/figures/                        The 12 figures of the source paper
governance/                            Language rules (D-004, standards embargo)
change-requests/                       Change request procedure and CR-DE-001
scripts/                               DECU calculator and repository validators
metamodel-pointer.yaml                 Pointer to the OpenDEA metamodel
VERSION, CHANGELOG.md                  Version and change history
```

## Specification contents

| Section | Title |
|---|---|
| 1 | Executive Summary |
| 2 | Introduction |
| 3 | The Step Shift: Why Now? |
| 4 | Defining "Digital Employee" (authoritative Definition, hallmarks, DNA test, DEP) |
| 5 | The CHRO's New Playbook (DECU capacity modeling, OQ, ethical charter) |
| 6 | How Digital Employees Operate (symbiosis, grunt work transfer, escalation, 24/7) |
| 7 | Redefining Human Contribution (de-drudgery, compressed work week, balance) |
| 8 | Market and Procurement Management (DECU/HPI/OQ, portfolio planning, investment) |
| 9 | Legal and Social Guardrails (liability, global landscape, social license) |
| 10 | Call to Action (foundation, acceleration, scaling) |
| 11 | Recommendations (CEO, COO, CHRO, CFO) |
| 12 | Conclusion, terms and abbreviations, references |
| 13 | Administrative Appendix (version history, acknowledgments) |
| A | Reference Digital Employee Role Taxonomy |
| B | Sample Digital Employee Charter |
| C | Sample Digital Employee Business Case Template |
| D | Sample Key Performance Indicators Dashboard |

## OpenDEA alignment

`de:DigitalEmployee` specializes `dea:Actor` ("a performer of enterprise
processes - human, team, system, or AI agent"). Its typed relationships resolve
into OpenDEA catalogs:

- `performs -> Role` (`technehub-labs/dea-catalog-roles`)
- `requires -> Skill` (`technehub-labs/dea-catalog-skills`)
- `supports -> BusinessCapability` (`technehub-labs/dea-catalog-business-capabilities`)
- `participates_in -> BusinessProcess` (`technehub-labs/dea-catalog-business-processes`)
- `measured_by -> Metric` (`technehub-labs/dea-catalog-metrics`)
- `accountable_to -> Actor` (`technehub-labs/dea-catalog-actors`)
- `member_of -> OrganizationalUnit` (`technehub-labs/dea-catalog-organizational-units`)
- `held_by -> DigitalIdentity` (`technehub-labs/dea-catalog-digital-identities`)
- `answerable_to -> Stakeholder` (`technehub-labs/dea-catalog-stakeholders`)

Instances assert external targets as `unverified` until the target catalog
publishes the entity.

## Machine assets

[`docs/machine-assets-task-register.md`](docs/machine-assets-task-register.md)
identifies the tasks that turn this specification into machine assets:

- **MA-N (normative):** schemas, the DNA test decision table, DECU/HPI/OQ as
  data, autonomy and escalation rule sets, conformance mapping, lint
  configuration.
- **MA-A (automation):** ingestion pipeline, DECU calculator, validators in CI,
  template instantiation, business-case modelling.

## Validation

```
python3 scripts/validate.py
```

Checks D-004 character rules, the standards embargo, YAML/JSON well-formedness,
instance conformance to the JSON Schema, and DNA test coherence.

## License

Creative Commons Attribution 4.0 International (CC BY 4.0). See `LICENSE`.

## Attribution

Distilled from "Digital / AI Employee v1.0.0" (2026), author Emmanuel A.
Otchere. This repository is an independent distillation and extension; the
source document's sponsoring programme is withheld per
`governance/language-rules.md`.
