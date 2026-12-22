# Changelog - Digital Employee Concept Repository

All notable changes to this repository are documented here. The format follows
Keep a Changelog; versioning follows SemVer.

## [0.1.0] - 2026-12-22

### Added

- Seed of the repository: structure, README, and initial content.
- Full distilled specification under `docs/specification/` (sections 0 to 12,
  appendices A to E), distilled from the seminal paper "The Digital Employee -
  A Definition", version 1.0.0-v4 (2026-12-22). The Definition in section 3 is
  earmarked as the authoritative statement of the concept.
- Metamodel extension `model/digital-employee.yaml`: `de:DigitalEmployee` as a
  specialization of the OpenDEA core entity `dea:Actor`, with properties, forms
  and typed relationships to OpenDEA catalogs (roles, skills, actors, business
  capabilities, business processes, metrics, stakeholders, organizational
  units, digital identities).
- JSON Schema `model/schemas/digital-employee.schema.json` for Digital Employee
  instances, and form definitions under `model/forms/`.
- Catalog seed under `catalog/entities/v1-alpha/`: the five Digital Employee
  roles of Appendix A as entity instances.
- Templates under `templates/`: charter, business case, KPI dashboard.
- Figures extracted from the source paper under `assets/figures/`.
- Machine Assets Task Register (`docs/machine-assets-task-register.md`):
  identified tasks that lead to machine assets, split into normative and
  automation classes.
- Governance notes (`governance/language-rules.md`).
