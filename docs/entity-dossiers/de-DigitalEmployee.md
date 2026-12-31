# Entity Dossier: `de:DigitalEmployee`

**Record id:** `de:DigitalEmployee`
**Type:** Concept | **Status:** emerging (upstream), active (this repository)
**Metamodel:** `dea-metamodel` at the release pinned in `upstream-pin.yaml`

---

## 1. Definition

A Digital Employee is a non-human actor that holds an organisational role,
discharges the duties of that role under delegated authority, and is
accountable to a named human principal.

It is a specialisation of the upstream `actor_type: ai-agent`. It is **not** a
new actor type: the upstream enum is `human`, `team`, `system`, `ai-agent`,
`hybrid`, and the Digital Employee is an `ai-agent` further specified.

## 2. What distinguishes it

An agent that performs work is not thereby an employee. The difference is
deontic, not functional, and it is stated at three levels:

- **Duty.** The Digital Employee discharges duties. It has an exclusion set as
  well as a duty set: what it does not do is part of the definition.
- **Delegated authority.** Authority comes from delegation by a principal, with
  stated conditions, duration and revocation terms. It is not its own
  configuration.
- **Accountability.** A named human principal is answerable for it. The
  escalation target is the route upward under pressure; the accountable
  principal is standing.

Standing organisational identity, a governed service lifecycle, and required
oversight complete the set.

## 3. The six hallmarks

| Hallmark | Statement |
|---|---|
| `roleBasedTaskOwnership` | Work is owned by a role, not by a task list. The role bounds what may be done. |
| `boundedAutonomy` | Authority is bounded and delegated. Autonomy is a function of the delegation, not a property of the agent. |
| `persistentOrgIdentity` | The identity is standing, attributable to an organisational unit, and survives changes of task and of agent instance. |
| `collaborativeCapability` | It works with human colleagues and with other Digital Employees, and that collaboration is part of the role. |
| `lifecycleGovernance` | The service lifecycle is governed: onboarding, charter, review, change, retirement. |
| `auditabilityCompliance` | Every action is auditable against a named principal, a stated authority and a recorded decision. |

## 4. Consumption contract

A consumer of a Digital Employee record may rely on:

1. `role` naming the role held, with its authority, constraints, oversight,
   escalation and accountable principal.
2. `relationships[]` using canonical upstream relationship ids, each carrying a
   direction and a verification status.
3. `catalog_ref` blocks naming upstream records by their canonical id at a
   pinned revision, never by repository slug.
4. `hallmarks` asserting all six, with the evidence that supports each.

A consumer may NOT rely on:

1. Any upstream role mapping for a Digital Employee role category. No such
   mapping is claimed; see `docs/distinctness-register.md`.
2. That an unpublished upstream reference has been admitted. Where the owning
   catalogue has not published the record, the reference says so and names the
   contribution that will supersede it; see `contributions/README.md`.

## 5. Material resources

| Resource | Where |
|---|---|
| Specification | `docs/specification/` |
| Model and relationships | `model/` |
| Instance form | `model/forms/instance.form.yaml` |
| Worked example | `examples/hybrid-team/` |
| Conformance probe | `scripts/probe_conformance.py` |
| Upstream population snapshot | `docs/traceability/upstream-population.yaml` |
| Source fidelity map | `docs/traceability/source-fidelity.yaml` |
| Distinctness argument | `docs/distinctness-register.md` |
| Recurrence evidence position | `docs/family-recurrence-register.md` |

## 6. Grounding

The concept is grounded in the source specification, whose normative content
is mapped in `docs/traceability/source-fidelity.yaml`. The source document is
not redistributed. The concept's structure is grounded in the upstream
metamodel at the pinned release, against which conformance is probed
mechanically.

## 7. Upward standing

The concept is an **emerging concept** upstream. The upstream concept
catalogue's promotion path runs from an emerging concept through definition,
relationship, profile, semantic stabilisation and metamodel candidacy to
foundational metamodel. That path is not complete. The two propositions this
organisation intends to make upward are prepared in
`change-requests/` and are not yet submitted.
