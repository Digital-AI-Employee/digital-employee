# Digital Employee - Concept Repository: Authoritative Definition, Specification, Model, Catalog, and Templates

This repository is the seed for researching, discovering, postulating,
designing, developing, and advancing the topic of **AI Agents as demotic
extensions of the classic human employee**. It carries the seminal work that
defines the concept of the Digital Employee, distilled from the paper "The
Digital Employee - A Definition" (version 1.0.0-v4, 2026-12-22), and structures
it for further development as an authoritative piece of work.

Aspects that relate to business capabilities, business processes, skills,
roles, actors, metrics, stakeholders, organizational units, and digital
identities are leveraged from and referenced to [OpenDEA](https://github.com/OpenDEA)
(the Open Digital Enterprise Architecture programme and its catalog
repositories); see [OpenDEA alignment](#opendea-alignment).

## The Definition (authoritative)

> **A Digital Employee is an AI-powered software agent or a constellation of
> agents designed and legally deployed to execute tasks and functions
> traditionally performed by human employees. It integrates into the enterprise
> not merely as a tool, but as a digital worker capable of reasoning, deciding,
> and acting with a defined scope of autonomy.**

This statement, maintained in
[specification section 3](docs/specification/specification-section-03-digital-employee.md),
is the authoritative definition of the concept. It changes only by change
request (see `change-requests/`).

## The six hallmarks

An AI system qualifies as a Digital Employee only if all six hold:

1. **Performs Real Work** - not a passive assistant; executes consequential,
   end-to-end workflows.
2. **Takes Instructions and Direction** - does not define its own goals;
   receives mission, scope, and targets from a manager.
3. **Autonomy within Guardrails** - bounded autonomy: independent execution
   inside policies, permissions, and escalation triggers.
4. **Accountable to Someone** - a named human owner accountable for behavior,
   output, and compliance.
5. **Represents the Enterprise** - actions reflect the brand, tone, and
   policies; it represents, not merely operates.
6. **Accesses Enterprise Systems** - operates through governed identities and
   permissions across enterprise systems.

The six hallmarks are applied as a disqualifying DNA test in
[section 3.2](docs/specification/specification-section-03-digital-employee.md).

![Figure 3.1 - The Digital Employee mental framing](assets/figures/figure-3-1-digital-employee-mental-framing.png)

## Repository map

| Path | What it holds |
|---|---|
| `docs/specification/` | The full distilled paper: sections 0 to 12 and appendices A to E |
| `model/` | `de:DigitalEmployee` metamodel extension, instance schema, form definitions |
| `catalog/` | Entity instances: the Appendix A role taxonomy seed |
| `templates/` | Charter, business case, and KPI dashboard templates |
| `assets/figures/` | Figures extracted from the source paper |
| `docs/machine-assets-task-register.md` | Tasks that produce machine assets, normative and automation |
| `governance/` | Language rules (character discipline, standards embargo, titling) |
| `change-requests/` | Change request process and records |
| `metamodel-pointer.yaml` | The OpenDEA metamodel version this repo aligns to |

## Key measures of the concept

- **DECU - Digital Employee Capacity Unit**: work capacity delivered by digital
  employees, measured in equivalent human work hours (sections 7.1, 8.2).
- **HPI - Human Potential Index**: the extent to which the human workforce is
  liberated for higher-order cognitive, social, and emotional work (section 7.2).
- **OQ - Organizational Quotient**: the organization's ability to integrate,
  govern, and scale a hybrid workforce (section 7.3).

## OpenDEA alignment

`de:DigitalEmployee` specializes the OpenDEA core entity `dea:Actor` ("a
performer of enterprise processes - human, team, system, or AI agent"). Its
typed relationships resolve into the OpenDEA catalog family
(`technehub-labs/dea-catalog-*`): `performs` into roles, `requires` into
skills, `supports` into business capabilities, `participates_in` into business
processes, `measured_by` into metrics, `accountable_to` into actors and
stakeholders, `held_by` into digital identities, `member_of` into
organizational units. See `model/digital-employee.yaml` and
`metamodel-pointer.yaml`.

## Roadmap

The next work is queued in the
[Machine Assets Task Register](docs/machine-assets-task-register.md):
normative assets (schemas, conformance mappings, rule sets) and automation
assets (calculators, generators, validators, pipelines).

## License

Content in this repository is licensed under
[Creative Commons Attribution 4.0 International (CC-BY-4.0)](LICENSE).
Attribute as: "Digital Employee Concept Repository, Digital-AI-Employee,
distilled from 'The Digital Employee - A Definition' v1.0.0-v4 by
Emmanuel A Otchere."
