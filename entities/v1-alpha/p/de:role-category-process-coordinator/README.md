# Process Coordinator

**Record id:** `de:role-category-process-coordinator`
**Type:** DigitalEmployeeRoleCategory | **Lifecycle:** active (v0.1.0)
**Path:** `entities/v1-alpha/p/de:role-category-process-coordinator/de:role-category-process-coordinator.yaml` (derived from the id; entity-storage-layout.md S5)

Workflow manager, scheduler, compliance checker.

**Shard:** `p`, by the upstream CR-MET-024 shard rule: the namespace and the
type prefix are stripped from the id and the first letter of the name part is
taken.

**This is a local concept type.** It is a Digital Employee role category from
the source specification's Appendix A. It is not an upstream `dea:Role` record
and no upstream role mapping is claimed; see `docs/decisions/ADR-DE-003.md` and
`docs/distinctness-register.md`.
