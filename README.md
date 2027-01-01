# The Digital Employee

**An authoritative definition, specification, model, catalog, and research
programme for AI agents as demotic extensions of the classic human employee.**

The Digital Employee is an AI-enabled, organizationally integrated non-human
agent that is employed: it holds a role, reports to a unit, answers to a named
human, is measured against stated standards, and can be ended. It is not a tool
with a licence.

This repository is the seed for researching, discovering, postulating,
designing, developing and advancing that concept. It carries the distilled
seminal paper as its specification, expresses the concept as machine assets
aligned to the [OpenDEA metamodel](https://github.com/technehub-labs/dea-metamodel),
and separates the open research programme from the normative content so the
specification can stay authoritative while the programme stays open.

## Scope

**In scope.** The authoritative definition of the Digital Employee, its
distilled specification, the model that expresses the concept as machine
assets aligned to the upstream metamodel, the role-category catalogue, the
templates, the research programme, the traceability records, and the decision
records that bind them.

**Out of scope.** The content of the sibling repositories. Each sibling holds
its own content and declares a conformance position against this repository.
This repository holds the concept they specialise, and does not hold their
material.

**Out of scope.** The general enterprise content of the upstream OpenDEA
catalogues. Roles, skills, actors, business capabilities, business processes,
metrics, digital identities, organizational units and stakeholders remain
upstream's. This repository cites them through the pinned pointer in
`upstream-pin.yaml` and does not restate them.

**Out of scope.** The source paper itself. It is not redistributed here;
`docs/traceability/source-fidelity.yaml` maps its normative content to this
repository's distillation so a reader holding the source can check the
fidelity without this repository distributing it.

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

1. **Role-Based Task Ownership** - holds a defined organizational role with
   owned tasks, not a generic tool invocation.
2. **Bounded Autonomy** - operates independently within explicit authority
   limits and approval gates, with autonomy calibrated to risk.
3. **Persistent Org Identity** - carries a sustained organizational identity
   that persists over time.
4. **Collaborative Capability** - works with humans and other agents through
   defined delegation, handoff and escalation patterns.
5. **Lifecycle Governance** - is created, onboarded, reviewed, improved and
   decommissioned under an explicit lifecycle.
6. **Auditability and Compliance** - produces decision logs, telemetry and
   explanations sufficient for audit and regulatory review.

> If you cannot "fire" your AI tool for poor performance, it is not a Digital
> Employee. Firing implies a role, accountability, and a lifecycle predicated on
> goal ownership with organizational performance obligations.

The pass/fail matrix (the "DNA test") that separates a Digital Employee from an
AI Agent, ChatBot, CoPilot, Autonomous Agent, RPA Bot and Virtual Assistant is
machine-readable in [`model/dna-test.yaml`](model/dna-test.yaml), and is
enforced by the repository validator.

### What a Digital Employee is not

The distinction is load-bearing, and the specification treats it as a
qualification test rather than a matter of emphasis.

| Not this | Because |
|---|---|
| An AI Agent | An agent has capability. A Digital Employee additionally has an organizational identity, a role and an accountable human. |
| A ChatBot or Virtual Assistant | A conversational interface has no operational agency, no role and no accountability. |
| A CoPilot | A co-pilot assists a human who retains the goal. A Digital Employee owns tasks in its own right. |
| An autonomous agent | Autonomy without an authority boundary, an oversight arrangement and an escalation target is a governance failure, not a capability. |
| A renamed application | Renaming an existing system does not make it an agent, and certainly does not make it employed. |

## The measurement model

| Metric | Meaning | Formula |
|---|---|---|
| **DECU** (Digital Employee Capacity Unit) | Productive equivalent of one human hour at specified task complexity | Base Agent Hours x Task Complexity Factor x Quality Adjustment x Integration Coefficient |
| **HPI** (Hybrid Productivity Index) | Combined human-digital team output | (Human Output Score x Digital Output Score x Synergy Factor) / (Human Hours + DECU Equivalent) |
| **OQ** (Orchestration Quotient) | Human effectiveness in directing Digital Employees | Five dimensions: Goal Clarity, Delegation Precision, Feedback Quality, Escalation Judgment, Integration Skill |

Machine-readable definitions: [`model/metrics.yaml`](model/metrics.yaml).
Calculator: [`scripts/decu.py`](scripts/decu.py).

Autonomy is never a boolean. The specification calibrates it against risk and
reversibility, which is why the tiers in the model are named behaviours rather
than levels of freedom.

## OpenDEA alignment

`de:DigitalEmployee` is an actor that is also an agent. The core
specialisation is `dea:Actor`; the agent refinement is declared at profile
level in [`profiles/digital-employee/profile.yaml`](profiles/digital-employee/profile.yaml).
Both decisions are recorded in
[`docs/decisions/ADR-DE-001.md`](docs/decisions/ADR-DE-001.md).

The upstream metamodel is pinned to a released tag, and the pin resolves:

| | |
|---|---|
| Upstream | [technehub-labs/dea-metamodel](https://github.com/technehub-labs/dea-metamodel) at tag `v1.0.0` |
| Path | `metamodel/dea-metamodel.yaml` |
| Sha256 | `1dbf8ac92193b24ae93cab52f362872324307014e14494dd3f3f71fa17e8d546` |

Every relationship in the model binds a canonical upstream relationship id, in
the canonical direction, with both ends admitted by that relationship's own
type lists:

| Digital Employee | Upstream relation | Direction |
|---|---|---|
| Responsible for a role | `dea:responsible-for` | outbound |
| Performs a business process | `dea:performs` | outbound |
| Supports a business capability | `dea:supports` | outbound |
| Uses a digital identity | `dea:uses` | outbound |
| Holds an agent skill | `dea:has-skill` | outbound |
| Is authorized by an authority | `dea:authorized-by` | outbound |
| Is constrained by a policy | `dea:constrained-by` | outbound |
| Has human oversight | `dea:has-oversight` | outbound |
| Escalates to an actor | `dea:escalates-to` | outbound |
| Makes a decision | `dea:makes` | outbound |
| Accesses knowledge or memory | `dea:accesses` | outbound |
| Is accountable to a human actor | `dea:accountable-for` | inbound |
| Is delegated to by a human actor | `dea:delegates` | inbound |
| Is composed by an organizational unit | `dea:composes` | inbound |

Three relations the paper asserts are expressed as two-hop paths, because the
upstream metamodel admits the second hop only from a different kind of entity:
skills arrive through the role, measurement through the supported business
capability, and stakeholders through the performed business process. The
reasons are recorded in
[`docs/traceability/opendea-conformance.yaml`](docs/traceability/opendea-conformance.yaml),
together with five findings this repository cannot fix unilaterally and intends
to raise upstream.

**This alignment is checked, not asserted.** The probe reads the upstream entity
and relationship tables, not the upstream prose:

```
python3 scripts/probe_conformance.py <upstream metamodel> model/*.yaml
```

## Inbound references

The upstream artefacts this repository consumes, each at a pinned revision.

- `technehub-labs/dea-metamodel` - the metamodel this repository's model and
  profiles are expressed in, pinned by tag and by content checksum
- `technehub-labs/dea-architecture-framework` - the upstream architecture
  framework this repository's surfaces align to
- `technehub-labs/dea-catalog-roles` - the authority for general enterprise roles
- `technehub-labs/dea-catalog-skills` - the authority for general enterprise skills
- `technehub-labs/dea-catalog-actors` - the authority for general enterprise actors
- `technehub-labs/dea-catalog-business-capabilities` - the authority for business capabilities
- `technehub-labs/dea-catalog-business-processes` - the authority for business processes
- `technehub-labs/dea-catalog-metrics` - the authority for enterprise metrics
- `technehub-labs/dea-catalog-digital-identities` - the authority for digital identities
- `technehub-labs/dea-catalog-organizational-units` - the authority for organizational units
- `technehub-labs/dea-catalog-stakeholders` - the authority for stakeholders

## Outbound references

The sibling repositories that build on this concept. Each declares a
conformance position against this repository, which is the reference point for
the position.

- `Digital-AI-Employee/digital-employee-reference-architecture` - how the
  concept decomposes into surfaces and their boundaries
- `Digital-AI-Employee/digital-employee-organisational-model` - organisational
  concepts and models
- `Digital-AI-Employee/digital-employee-workforce-model` - workforce
  composition and operating models
- `Digital-AI-Employee/digital-employee-research` - the non-normative research
  programme
- `Digital-AI-Employee/digital-employee-role-catalog` - the governed catalogue
  of Digital Employee roles
- `Digital-AI-Employee/digital-employee-skill-catalog` - the catalogue of
  Digital Employee skills
- `Digital-AI-Employee/digital-employee-pattern-catalog` - reusable Digital
  Employee patterns
- `Digital-AI-Employee/digital-employee-conformance` - conformance requirements
  and qualification evidence
- `Digital-AI-Employee/digital-employee-maturity` - maturity models and
  assessment instruments
- `Digital-AI-Employee/digital-employee-toolkit` - practical tools and templates
- `Digital-AI-Employee/digital-employee-reference-implementation` - the worked
  instance
- `Digital-AI-Employee/digital-employee-demonstrators` - experimental
  demonstrators
- `Digital-AI-Employee/digital-employee-governance` - institutional governance
- `Digital-AI-Employee/digital-employee-standards` - standards development and
  publication

## Repository map

```
docs/specification/         Distilled paper: sections 1-13 and appendices A-D
docs/decisions/             Architecture decision records (ADR-DE-001 .. 005)
docs/traceability/          Source fidelity map and OpenDEA conformance record
docs/machine-assets-task-register.md   Tasks leading to machine assets
model/digital-employee.yaml            de:DigitalEmployee, the local extension
model/relationships.yaml               Canonical OpenDEA relationship bindings
model/dna-test.yaml                    The DNA test as an evaluable decision table
model/metrics.yaml                     DECU, HPI and OQ definitions as data
model/schemas/                         JSON Schema for Digital Employee instances
model/forms/                           Instance, charter, business case, KPI dashboard
profiles/digital-employee/             The local profile over the upstream agentic profile
entities/v1-alpha/                     The catalogue: Appendix A role categories
                                      as entity instances, at the upstream entity
                                      path
CATALOG.yaml                           The catalogue index
EVIDENCE.md, GOVERNANCE.md             The method documents, in the upstream shape
dependencies.yaml                      The upstream artefacts this catalogue
                                      consumes, each at an immutable revision
schemas/entity.schema.json             The catalogue record envelope
reconciliation/                        The entity system and authorship registries
contributions/                         Candidate contributions to upstream catalogues
docs/derived/                          Tables derived from the specification
research/                              The open research programme (non-normative)
examples/                              Worked examples (non-normative)
templates/                             Charter, business case, KPI dashboard templates
assets/figures/                        The twelve figures, with a provenance manifest
governance/                            Language rules and source rights
change-requests/                       Change request procedure and open CRs
scripts/                               Conformance probe, DECU calculator, validators
metamodel-pointer.yaml                 The allocation projection: where this
                                      repository sits in OpenDEA
upstream-pin.yaml                     The immutable pin on the upstream metamodel
                                      revision that was verified against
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
| 6 | How Digital Employees Operate (symbiosis, delegation, escalation, 24/7) |
| 7 | Redefining Human Contribution (de-drudgery, compressed work week, balance) |
| 8 | Market and Procurement Management (DECU/HPI/OQ, portfolio planning, investment) |
| 9 | Legal and Social Guardrails (liability, global landscape, social license) |
| 10 | Call to Action (foundation, acceleration, scaling) |
| 11 | Recommendations (CEO, COO, CHRO, CFO) |
| 12 | Conclusion, terms and abbreviations, references |
| 13 | Administrative Appendix (version history, acknowledgements) |
| A | Reference Digital Employee Role Taxonomy |
| B | Sample Digital Employee Charter |
| C | Sample Digital Employee Business Case Template |
| D | Sample Key Performance Indicators Dashboard |

## The research programme

Everything under [`research/`](research/) is **non-normative**. It may propose,
challenge or refine the specification, but only a change request can alter
normative content. The programme is seeded with twelve research questions,
eight hypotheses, four bounded experiments and an evidence register.

The evidence register is deliberately honest about its current state: the
primary source and this repository's own verified material are registered, and
the absence of independent external evidence is recorded as such rather than
papered over.

## Source fidelity

Every normative claim in this repository traces to the source document, and
every figure carries recorded provenance: figure number, caption, source page,
extraction method and verification method.

- Source map: [`docs/traceability/source-fidelity.yaml`](docs/traceability/source-fidelity.yaml)
- Figure provenance: [`assets/figures/manifest.yaml`](assets/figures/manifest.yaml)

Figures were verified computationally rather than by eye. Each of the twelve
maps to exactly one source page; ten match that page's embedded raster by
aspect ratio to within 0.35 percent, and the remaining two, whose pages are
predominantly vector artwork, were confirmed by direct pixel comparison
against a render of the claimed page.

The source document itself is not redistributed here. See
[`docs/decisions/ADR-DE-005.md`](docs/decisions/ADR-DE-005.md) and
[`governance/source-rights.md`](governance/source-rights.md).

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

Checks D-004 character rules, the standards embargo, YAML and JSON
well-formedness, image link resolution, DNA test coherence, catalog entity
conventions and metric range well-formedness.

```
python3 scripts/probe_conformance.py <upstream metamodel> model/*.yaml
```

Checks the model against the pinned upstream metamodel: entity resolution,
relationship admissibility and direction, specialisation chain legality, pin
resolution and path admissibility. Both scripts exit non-zero on failure, and
both are exercised by negative tests so the gates are not false-green.

## Governance

The Definition, the model, the schemas, the forms and the catalog entities
change only by change request, recorded in [`change-requests/`](change-requests/).
Language rules, including the standards-body embargo, are in
[`governance/language-rules.md`](governance/language-rules.md).

## License

Creative Commons Attribution 4.0 International (CC BY 4.0). See `LICENSE`.

## Attribution

Distilled from "Digital / AI Employee v1.0.0" (2026), author Emmanuel A.
Otchere. This repository is an independent distillation and extension; the
source document's sponsoring programme is withheld per
`governance/language-rules.md`.