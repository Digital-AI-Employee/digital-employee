# Governance: Change Control, Records, Acceptance

Normative for how this repository changes. Established by `CR-DE-001` and
extended by the change requests that followed it.

---

## 1. Change control

| Change | Requirement |
|---|---|
| Catalogue method (this document set) | Change Request (`CR-DE-*`) |
| Entity record admission or removal | Evidence trail plus review, per `EVIDENCE.md` |
| Record shape (`entities/v1-alpha/`) | Schema-valid against `schemas/entity.schema.json`; CI blocking |
| Cross-catalogue references | Must resolve per `scripts/check_catalog_refs.py` and be backed per `scripts/check_candidate_contributions.py` |
| Upstream pin | The released upstream tag and its content hash, in `upstream-pin.yaml` |
| Record shape | Owned by `dea-metamodel`; reconciled here via CR, never redefined |
| Licence class of a path | `docs/licence-classes.yaml`; enforced by `scripts/check_licence_classes.py` |

## 2. Change Request conventions

1. **Series tag.** `CR-DE` (Digital Employee). Numbers sequential.
2. **Land as authored.** An accepted CR ships verbatim to
   `change-requests/CR-DE-NN.md`; status changes are recorded by later PRs,
   not by editing the landed CR.
3. **Proposal PR shape.** A CR proposal PR ships exactly the CR document, the
   `change-requests/README.md` index row, and the README pointer.
4. **One phase per PR.** Each phase ships a visible deliverable; the PR body
   states deliverables, verification and evidence.

## 3. Roles

| Role | Responsibility |
|---|---|
| Catalogue steward | Owns the method documents, the CR pipeline, and promotion decisions. Currently: eaojnr. |
| Semantic reviewer | Definition quality, taxonomy fit, naming conformance. |
| Architectural reviewer | Relationship correctness against the pinned metamodel, layer boundaries, cross-catalogue resolution. |

One person may hold multiple roles; the review recording is mandatory
regardless.

## 4. Acceptance recording

1. Every lifecycle transition is recorded on the record's provenance.
2. Admission requires: schema validation green, the conformance probe
   reporting zero defects, the cross-catalogue checks green, and both review
   outcomes recorded.
3. Post-merge CI must be green.
4. A shipped CR closes with an objective scorecard: deliverables, verification
   results, live URLs.

## 5. Authority and boundaries

| Authority | Owns | This repository |
|---|---|---|
| `dea-metamodel` | Entity and relationship structure; record shape; relationship vocabulary | Consumes via the pinned release; reconciles via CR, never redefines |
| `dea-architecture-framework` (OpenDEAM) | Layer and building-block allocation; entity lifecycle status | Consumes via the pinned model; `metamodel-pointer.yaml` is the allocation projection |
| `dea-catalog-roles` | The `roles:` id namespace | References must resolve; contributions raised through `contributions/` |
| `dea-catalog-skills` | The `skills:` id namespace | References must resolve |
| `dea-catalog-actors` | The `actors:` id namespace | References must resolve |
| `dea-catalog-concepts` | The concept promotion path | The Digital Employee concept is **emerging**, not yet promoted |

## 6. Writing conventions

All shipped documents use Design Specification tone: declarative, no "we
should". Authorship-bearing fields carry the organisation's authorship rule per
`reconciliation/authorship-fields.yaml`. Agent roles are recorded in the CR
chain, not in published artefacts.

## 7. References

- Evidence: [`EVIDENCE.md`](EVIDENCE.md)
- Licensing: [`docs/licensing.md`](docs/licensing.md)
- Distinctness: [`docs/distinctness-register.md`](docs/distinctness-register.md)
- Entity system: `reconciliation/entity-system-registry.yaml`
