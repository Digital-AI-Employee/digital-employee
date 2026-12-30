# Family Recurrence Register

Where the six Digital Employee role categories recur, and the honest state of
that evidence.

A recurrence register answers a narrow question: does the thing this catalogue
names appear again, elsewhere, independently? Without it, "Digital Employee"
is a name with no purchase, and a reader cannot tell a general concept from
one instance of a vendor's product.

---

## 1. What recurrence means here

Recurrence is not repetition of a name. It is the appearance of the same
**responsibility** in a different enterprise, arrived at from a different
source class, evidenced independently.

| Level | Meaning | Admissible for admission |
|---|---|---|
| Named | The responsibility appears in one source class | No. Registered as candidate only. |
| Corroborated | The responsibility appears in two independent source classes | Candidate remains candidate; evidence strengthened. |
| General | The responsibility recurs across three or more industries | Generalisable as a class. |
| Distinct | The responsibility is not a duplicate of another catalogued one | Eligible for admission. |
| Reviewed | Semantic and architectural review recorded | Admitted. |

This is the upstream rating scale (`EVIDENCE.md` section 3), applied to the
Digital Employee concept rather than to a role.

## 2. Current position

| Category | Named | Corroborated | General | Distinct | Reviewed | Current rating |
|---|---|---|---|---|---|---|
| Information Worker | source specification | not yet evidenced | not yet evidenced | argued, preliminary | pending | E1 |
| Process Coordinator | source specification | not yet evidenced | not yet evidenced | argued, preliminary | pending | E1 |
| Customer Interface | source specification | not yet evidenced | not yet evidenced | argued, preliminary | pending | E1 |
| Knowledge Specialist | source specification | not yet evidenced | not yet evidenced | argued, preliminary | pending | E1 |
| Decision Support | source specification | not yet evidenced | not yet evidenced | argued, preliminary | pending | E1 |
| Creative Partner | source specification | not yet evidenced | not yet evidenced | argued, preliminary | pending | E1 |

The Digital Employee concept itself: **E5 within this repository**, and
**emerging** upstream. These are different standings and are recorded
separately. The concept has been reviewed against the pinned metamodel, its
conformance is probed mechanically, and its distinctness is argued. That makes
it authoritative *here*. It does not make it admitted *upstream*: the upstream
concept catalogue's promotion path is not complete.

## 3. The honest gap

**The evidence position is weak and deliberately reported as weak.**

All six categories rest on a single source class: the originating
specification. That is E1 on the upstream scale, and E1 is explicitly
"registered as candidate only". The register does not claim more than the
evidence supports.

What would move each category to E2:

- **Information Worker**: an enterprise job architecture or competency framework
  that independently names information-handling roles across industries.
- **Process Coordinator**: a team-topologies or process-management source
  that independently names coordination roles.
- **Customer Interface**: a service-management source that independently names
  customer-facing operating roles.
- **Knowledge Specialist**: a knowledge-management source that independently
  names specialist knowledge roles.
- **Decision Support**: a decision-analysis or BI source that independently
  names decision-support roles.
- **Creative Partner**: a design or content-production source that
  independently names creative production roles.

None of these has been gathered. The register records the gap rather than
closing it by assertion.

## 4. Why the gap is acceptable here

The six categories are **role categories**, not enterprise role records. They
classify the kinds of work a Digital Employee may do. The requirement for
E2 to E5 admission applies to a claim that a responsibility recurs across
enterprises, and this catalogue makes no such claim about the categories.

What this catalogue does claim is that the six categories exhaust the
functional space the source describes. That claim is checkable against the
source and is recorded in `docs/traceability/source-fidelity.yaml`.

The distinction matters: a category that is under-evidenced as a *general
enterprise role* can still be a sound *classification of a concept's own
variants*. The failure it would invite, a reader treating "Decision Support"
as the name of a general enterprise job, is prevented by the record type and
by the no-upstream-mapping statement in every record.

## 5. What this register is for

It is a tracking instrument. When a source class is gathered, the rating moves
here and the change request records it. It exists so that the progression is
visible and so that the moment the evidence arrives, the claim has somewhere
to be written down.

## 6. References

- Evidence method: [`EVIDENCE.md`](../EVIDENCE.md)
- Distinctness: [`docs/distinctness-register.md`](distinctness-register.md)
- Source fidelity: `docs/traceability/source-fidelity.yaml`
