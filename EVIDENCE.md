# Evidence: Method, Source Stances, Provenance

Normative for how evidence is gathered, rated and recorded in this catalogue.
Admission decisions cite this document.

---

## 1. Principle: research, not copy

The source document is an **evidence source, never a template**. The six role
categories recorded in this catalogue are inferred from the responsibilities
the source describes; they are not transcribed from any framework, and no
established taxonomy is copied into a record.

The source document is not redistributed by this repository.
`docs/traceability/source-fidelity.yaml` maps the source's normative content
to this repository's distillation so a reader holding the source can check
fidelity without this repository distributing it.

## 2. Source classes and stances

| Class | Stance |
|---|---|
| source-specification | The originating document. Establishes what the concept is and what it is not. Sufficient for the concept's definition; insufficient alone for a general enterprise role. |
| enterprise-architecture | Corroborates role and skill identity and the realisation pattern. Names never copied. |
| job-architecture | Evidences market recurrence of role definitions; naming-discipline caution. |
| internal-baseline | Reality check; never sufficient alone. |

## 3. Evidence ratings

Records carry an ordinal rating, E0 to E5, on the same scale the upstream role
catalogue uses in its `EVIDENCE.md` section 3.

| Rating | Meaning |
|---|---|
| E0 | Invented or single-source; not admissible |
| E1 | Named in one source class; registered as candidate only |
| E2 | Recurring across two independent source classes |
| E3 | Enterprise-generality argued: recurrence across industries or sectors |
| E4 | Distinctness argued: not a duplicate of another cataloged role |
| E5 | Reviewed and admitted canonical |

**The six role categories in this catalogue are rated E1.** The source
specification is a single source class, and the source asserts role
CATEGORIES, not enterprise role records. No upstream role mapping is claimed
for any of them. See `docs/decisions/ADR-DE-003.md` and
`docs/distinctness-register.md`.

**The Digital Employee concept record itself is rated E5** within this
repository: it has been reviewed against the upstream metamodel, its
conformance is probed against the pinned upstream release, and its distinctness
from `dea:Agent`, `dea:DigitalIdentity` and the upstream `ai-agent` actor type
is argued in `docs/distinctness-register.md`. Its upstream standing is
separate: it is an **emerging concept**, not yet promoted through the upstream
concept catalogue's promotion path.

## 4. Provenance

Every record carries a `metadata` block naming the catalogue and the metamodel
version it was written against. Relationships carry a `provenance` block with
`type`, `asserted_by` and `verification_status`, per the upstream
relationship-instance schema.

## 5. Cross-catalogue evidence

A `catalog_ref` into another catalogue is evidenced by that catalogue's
published entity list at the pinned revision. The published population of each
referenced catalogue is recorded in `docs/traceability/upstream-population.yaml`.
A reference to an entity the owning catalogue has not published is not
evidence-backed and must be backed by a raised contribution; see
`contributions/README.md`.

## 6. References

- Method: [`GOVERNANCE.md`](GOVERNANCE.md)
- Licensing: [`docs/licensing.md`](docs/licensing.md)
- Upstream pin: [`upstream-pin.yaml`](upstream-pin.yaml)
- Source fidelity: `docs/traceability/source-fidelity.yaml`
