# ADR-DE-003 - Treatment of the source role taxonomy

- Status: Accepted
- Date: 2026-12-27
- Deciders: Emmanuel A. Otchere (requester), Enterprise Architect (analysis)
- Affects: the Digital Employee concept repository and its OpenDEA conformance

## Context

The source paper's Appendix A gives six role categories: Information Worker,
Process Coordinator, Customer Interface, Knowledge Specialist, Decision Support
and Creative Partner. Each carries a human interaction mode and a risk level.

The question is whether these are OpenDEA `dea:Role` records, and therefore
things this repository should reference from the upstream roles catalog, or
whether they are a local taxonomy of role categories.


## Decision
- The six categories are retained as a local concept type, held in
  `catalog/entities/` with the source cited.
- They are NOT asserted as `dea:Role` instances and are NOT presented as
  records of the upstream roles catalog.
- The reason is evidential, not stylistic. The upstream role catalog contains
  742 entity files, and its records are specific occupational roles such as
  Capacity Management Auditor, each carrying an evidence rating and an evidence
  ladder. The paper's six categories are role CLASSES that a Digital Employee
  instance is deployed into. Asserting them as upstream roles would claim a
  catalog membership that no upstream record supports.
- Where a verified upstream role mapping exists it is recorded explicitly in
  the catalog entry, and until then the mapping is recorded as `unverified`.
  The paper's Appendix A carries no upstream role references, so no mapping is
  asserted.


## Consequences
- The taxonomy remains conceptually authoritative for the Digital Employee
  concept even though it is not an upstream catalog projection. It answers
  "what kind of role is this Digital Employee deployed into", which is a
  question about the concept rather than about the enterprise role inventory.
- The interaction mode and risk level values are retained as local enums
  because they are derived directly from the source and carry meaning within
  the concept.
- Risk levels remain meaningful inputs to the autonomy calibration described in
  the specification, which is where the paper uses them.


## Alternatives considered
- **Assert the six categories as upstream `dea:Role` records.** Rejected. It
  would claim upstream catalog membership that no upstream record supports, and
  the categories are role classes rather than occupational roles.
- **Drop the taxonomy and keep only upstream roles.** Rejected. The paper
  defines the taxonomy as part of the concept, and dropping it would lose the
  distinction between role classes that the Digital Employee concept depends
  on.


## Evidence and references
- Source paper Appendix A, "Reference Digital Employee Role Taxonomy".
- Upstream roles catalog `technehub-labs/dea-catalog-roles`, 742 entity files
  under `entities/v1-alpha/`, for example
  `entities/v1-alpha/c/roles:role-capacity-management-auditor/`.
- Upstream `dea:Role` definition: "A defined set of required Skills and
  responsibilities that an Actor fulfills within an Organizational Unit."
- `catalog/entities/v1-alpha/` in this repository.

