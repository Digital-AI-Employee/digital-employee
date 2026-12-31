# Specification - Appendix A: Reference Digital Employee Role Taxonomy

*Source paper, Appendix A. Materialized as entity instances in
`entities/v1-alpha/`.*

| Role category | Record | Examples | Human interaction mode | Risk level |
|---|---|---|---|---|
| Information Worker | [`de:role-category-information-worker`](../../entities/v1-alpha/i/de:role-category-information-worker/de:role-category-information-worker.yaml) | Research assistant, data analyst, report generator | Analyze -> Assist -> Augment | Low-Medium |
| Process Coordinator | [`de:role-category-process-coordinator`](../../entities/v1-alpha/p/de:role-category-process-coordinator/de:role-category-process-coordinator.yaml) | Workflow manager, scheduler, compliance checker | Assist -> Augment | Medium |
| Customer Interface | [`de:role-category-customer-interface`](../../entities/v1-alpha/c/de:role-category-customer-interface/de:role-category-customer-interface.yaml) | Tier-1 support, FAQ bot, appointment setter | Augment (with human escalation) | Medium-High |
| Knowledge Specialist | [`de:role-category-knowledge-specialist`](../../entities/v1-alpha/k/de:role-category-knowledge-specialist/de:role-category-knowledge-specialist.yaml) | Legal research, medical literature review, technical documentation | augmented -> Assist | High |
| Decision Support | [`de:role-category-decision-support`](../../entities/v1-alpha/d/de:role-category-decision-support/de:role-category-decision-support.yaml) | Risk assessment, candidate screening, investment analysis | Assist (human decision) | High |
| Creative Partner | [`de:role-category-creative-partner`](../../entities/v1-alpha/c/de:role-category-creative-partner/de:role-category-creative-partner.yaml) | Content drafting, design iteration, code generation | Collaborative | Medium |

The six records are **local concept types**. The source asserts role
CATEGORIES, not enterprise role records, so no upstream `dea:Role` mapping is
claimed for any of them; see `docs/decisions/ADR-DE-003.md` and
`docs/distinctness-register.md`.