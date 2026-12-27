# CR-DE-002 - Correct the OpenDEA relationship bindings and the metamodel pin

**Status:** open, awaiting implementation landing
**Target:** `model/digital-employee.yaml`, `model/relationships.yaml`,
`metamodel-pointer.yaml`, `model/schemas/digital-employee.schema.json`,
`model/forms/*.form.yaml`, `docs/specification/specification-section-04-defining-digital-employee.md`

## Issue

The v0.2.0 model asserted nine relationships under locally minted ids
(`de:performs`, `de:requires`, `de:supports`, `de:participatesIn`,
`de:measuredBy`, `de:accountableTo`, `de:memberOf`, `de:heldBy`,
`de:answerableTo`). Checked against the upstream metamodel tables, six were
direction-inverted or named differently from upstream, one targeted an entity
that does not exist upstream, and two had no canonical counterpart.

The metamodel pointer named `v0.3.0`. The upstream tag list contains no
`v0.3.0` tag, so the pointer resolved to no artefact.

## Defects found, with upstream evidence

| Local assertion | Upstream finding | Correction |
|---|---|---|
| `de:measuredBy` targets `dea:Metric` | No entity `dea:Metric` exists upstream. The entity is `dea:PerformanceMetric`. | Target `dea:PerformanceMetric`, reached as a two-hop path because `dea:measured-by` does not admit `dea:Actor` as source at the pinned release. |
| `de:performs` targets `dea:Role` | `dea:performs` targets `dea:Behavior`, `dea:Orchestration`, `dea:BusinessFunction`, `dea:BusinessProcess`. The Actor-to-Role relation at the pinned release is `dea:responsible-for`. | Bind `dea:responsible-for`. Note that `dea:fulfills` is the semantically preferred relation but exists only on the branch head under Unreleased CR-MET-025. |
| `de:participatesIn` targets `dea:BusinessProcess` | The canonical relation is `dea:performs`. | Bind `dea:performs`. |
| `de:accountableTo` targets `dea:Actor` | `dea:accountable-for` runs from the accountable actor to the agent, not the reverse. | Assert `dea:accountable-for` with source `dea:Actor` and target `de:DigitalEmployee`. |
| `de:memberOf` targets `dea:OrganizationalUnit` | The canonical relation is `dea:composes`, running from the organizational unit to the actor it comprises. | Assert `dea:composes` with source `dea:OrganizationalUnit`. |
| `de:heldBy` targets `dea:DigitalIdentity` | The canonical relation is `dea:uses`. | Bind `dea:uses`. |
| `de:answerableTo` targets `dea:Stakeholder` | No upstream relation admits an Actor as the source of `dea:serves`. | Record as a two-hop path through the business process the instance performs. |
| `de:requires` targets `dea:Skill` | `dea:requires` admits `dea:Role` as its source, not an Actor. | Record as a two-hop path through the role. The relation that carries a skill directly onto an agent is `dea:has-skill`. |
| `specializes: dea:Actor` | `dea:Actor` is not an admissible source of `dea:specializes`; `dea:Agent` is. | Core specialisation stays `dea:Actor`; the agent refinement is declared at profile level, and is required for the Digital Employee to be an admissible source at all. |
| pointer pins `v0.3.0` | No such upstream tag. | Pin tag `v1.0.0`, commit `8da4ebf9`, verified path, file sha256, and a separate compatibility range. |

## Decision requested

Land the corrected bindings, the profile-level agent refinement, the corrected
pointer, and the schema and form updates that follow from them.

## Impact

Normative. The relationship vocabulary of every Digital Employee instance
changes, and so does the metamodel pin. The specification text is not
rewritten by this change; only its cross-references to the model's relationship
names are corrected.

## Verification

`scripts/probe_conformance.py` reads the upstream entity and relationship tables
and reports zero defects on the corrected model. Four negative tests fail
correctly, covering a non-existent target entity, an inverted direction, an
inadmissible source and an unknown specialisation base.
