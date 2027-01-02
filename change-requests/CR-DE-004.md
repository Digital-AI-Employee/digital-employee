# CR-DE-004 - Reconcile role-taxonomy identity and repository ownership

**Status:** proposed
**Owner:** Emmanuel A. Otchere
**Author:** Emmanuel A. Otchere
**Affects:** the Appendix A role taxonomy, its six machine-readable entity records, the canonical catalogue index, and the Digital Employee Role Catalogue

## 1. Objective

Establish one stable identity and one authoritative machine-readable home for the six Digital Employee role-taxonomy members defined by the source specification's Appendix A.

The canonical concept repository and the Digital Employee Role Catalogue currently contain two sets of six records with the same names, source, examples, interaction modes and risk levels:

- Canonical records: `de:role-category-*`, typed `DigitalEmployeeRoleCategory`.
- Proposed catalogue records in PR #1: `de:role-class-*`, typed `DigitalEmployeeRoleClass`.

The records describe the same six taxonomy members. They must not become parallel identities or competing canonical records.

## 2. Context and evidence

1. [ADR-DE-003](../docs/decisions/ADR-DE-003.md) accepted that Appendix A's six categories are local Digital Employee concept types, not upstream `dea:Role` records. It explicitly characterises them as role classes deployed into by a Digital Employee instance.
2. The canonical repository already publishes six stable entity identifiers in `CATALOG.yaml` and `entities/v1-alpha/`.
3. The proposed role-catalogue PR #1 creates six new identifiers with the same names and source, reproducing the Appendix A examples, interaction modes and risk levels.
4. The role-catalogue PR defines a useful distinction between a taxonomy member (which classifies a kind of work and carries no deontic authority) and a specific Digital Employee role (which carries duties, exclusions, authority, oversight and accountability). That distinction does not require a second identity for each Appendix A taxonomy member.
5. The organisation repository registry now identifies `digital-employee` as the sole normative home for the definition, specification, core model and CR-DE/ADR-DE process, while specialist catalogues may own governed machine-readable projections in their respective subject areas.

## 3. Decision requested

Approve the following coordinated treatment:

1. **Identity preservation.** Retain the six existing `de:role-category-*` identifiers as the stable identities of the Appendix A taxonomy members. Do not publish the parallel `de:role-class-*` identifiers as additional canonical entities.
2. **Type continuity.** Retain `DigitalEmployeeRoleCategory` as the entity type unless a separately justified metamodel change establishes a distinct type. The accepted ADR-DE-003 interpretation of these records as role classes is semantic clarification, not a reason to mint six new entity identities.
3. **Specialist catalogue ownership.** Make `digital-employee-role-catalog` the authoritative machine-readable home for the six taxonomy-member records and for governed specific Digital Employee role records. This is a repository ownership transfer, not a change to the meaning of the Digital Employee concept.
4. **Canonical concept boundary.** Keep the normative definition, Appendix A taxonomy rationale, interaction-mode and risk semantics, core model, and ADR-DE-003 in `digital-employee`. Update Appendix A's record links to the specialist catalogue after the transfer. Remove the six local entity copies and their entries from the canonical `CATALOG.yaml` only after the specialist catalogue contains the same identifiers and the coordinated validation passes.
5. **Specific-role distinction.** Keep specific roles distinct from taxonomy members. A specific role record must carry the deontic properties required by the role catalogue's method. A role class/category does not acquire duties or authority merely by being the class of a specific role.
6. **Upstream boundary.** Continue to treat `dea-catalog-roles` as the authority for general enterprise `dea:Role` records. This CR does not assert that Appendix A categories are upstream roles and does not bypass the upstream evidence and contribution process for recurring enterprise responsibilities.
7. **Migration traceability.** Record the six unmerged `de:role-class-*` proposal identifiers in the implementation evidence as rejected duplicate proposals, each mapped to its retained `de:role-category-*` identity. Do not create public aliases or active duplicate records.

## 4. Scope of coordinated implementation

The implementation is expected to include:

- Update the role-catalogue records and `CATALOG.yaml` to use the six retained `de:role-category-*` identifiers and the established entity type.
- Update entity paths, shard indexes, record READMEs, schemas and validators consistently.
- Update the canonical `CATALOG.yaml`, Appendix A record links and any derived artefacts or scripts that refer to the old local paths.
- Add explicit cross-repository ownership and dependency references.
- Reconcile CR-DEROLE-001 so its closure evidence describes the final identity-preserving implementation, not the unmerged duplicate identifiers.
- Record the migration mapping and exact commits in both repositories' change-control evidence.

The implementation must first inventory all references to the six current identifiers and paths in both repositories. No reference may be silently dropped.

## 5. Acceptance criteria

1. Exactly six active Appendix A taxonomy-member identities exist across the two repositories, using the retained `de:role-category-*` identifiers.
2. No active `de:role-class-*` duplicate records remain in the role catalogue.
3. All six specialist-catalogue records validate against the pinned metamodel and the catalogue's schema.
4. Canonical Appendix A links resolve to the specialist catalogue records.
5. The canonical `CATALOG.yaml` no longer claims local ownership of records transferred to the specialist catalogue.
6. The specialist catalogue's `CATALOG.yaml`, record paths, shard READMEs and entity READMEs agree exactly.
7. The six records retain their source provenance, examples, human interaction modes, risk levels and local-concept classification.
8. No Appendix A category is represented as an upstream `dea:Role` without a separate evidence-backed admission.
9. Specific-role deontic requirements remain intact and independently validated.
10. Both repositories' CI passes after the coordinated changes; CR closure occurs only after post-merge verification in both repositories.

## 6. Limits

This CR does not:

- change the authoritative Digital Employee definition;
- change the six Appendix A taxonomy members' substantive meaning;
- promote the six categories into the upstream enterprise role catalogue;
- admit the three specific roles as general enterprise roles;
- establish a new metamodel entity type without separate review;
- authorise duplicate identifiers, shadow records or back-references between the two repositories.

## 7. Verification and closure

**Implementation:** pending.

**Verification:** pending. Record the two repository PRs, merged commit SHAs, validator outputs, post-merge workflow runs and final six-record identity inventory before closure.

