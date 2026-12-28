# ADR-DE-001 - Placement of the Digital Employee in the OpenDEA entity hierarchy

- Status: Accepted
- Date: 2026-12-27
- Deciders: Emmanuel A. Otchere (requester), Enterprise Architect (analysis)
- Affects: the Digital Employee concept repository and its OpenDEA conformance

## Context

The source paper defines the Digital Employee as an entity that is simultaneously
an agent and an employee: it is an AI agent, and it is employed, with a role, a
reporting line, an accountable human manager, a lifecycle and a termination.

The upstream OpenDEA metamodel expresses enterprise agency through `dea:Actor`
and agent semantics through `dea:Agent`. The Digital Employee needs both, so the
placement had to be decided rather than defaulted.

## Analysis performed
The upstream metamodel at tag v1.0.0 was parsed and its entity and relationship
tables read directly. Three facts decided the question.

1. `dea:specializes` is defined upstream as: "The source is a more specific form
   of the target". Its source types (the more specific side) admit `dea:Agent`
   but NOT `dea:Actor`. Its target types (the more general side) admit
   `dea:Actor` but NOT `dea:Agent`.

2. The relations that carry agent semantics - `dea:has-skill`,
   `dea:authorized-by`, `dea:constrained-by`, `dea:has-oversight`,
   `dea:escalates-to`, `dea:accesses` - all admit `dea:Agent` as their source,
   and none of them admits `dea:Actor`.

3. The upstream agentic profile asserts, at
   `metamodel/profiles/agentic/agent.yaml`, that `dea:Agent` specialises
   `dea:Actor`, placing the agent inside the actor hierarchy.

Fact 1 and fact 2 together mean that an entity that is only an actor cannot
hold a skill, an authority, a policy, an oversight arrangement, an escalation
target or a knowledge access. The paper requires all six of those. Fact 1 also
means that `de:DigitalEmployee specialises dea:Agent` cannot be expressed as a
core `dea:specializes` instance at the pinned release, because `dea:Agent` is
not an admissible target of that relationship.


## Decision
- The Digital Employee is modelled as an actor that is also an agent.
- The core specialisation asserted in the model is `de:DigitalEmployee
  specialises dea:Actor`, which is admissible at the pinned release.
- The agent refinement is declared at profile level in
  `profiles/digital-employee/profile.yaml`, following the upstream profile
  convention that a profile may extend and specialise without redefining core
  semantics. No upstream core type list is modified.
- The refinement is load-bearing, not decorative: without `dea:Agent` in its
  ancestry, the Digital Employee is not an admissible source of
  `dea:specializes` at all, and none of the six agent-scoped relations would
  admit it. The conformance probe enforces this.
- The upstream type-list gap is recorded as a finding in
  `docs/traceability/opendea-conformance.yaml` and is intended to be raised
  with the upstream metamodel programme, so that a future release can express
  this link as a core specialisation.


## Consequences
- The Digital Employee carries both employee semantics and agent semantics, and
  neither half is optional.
- The repository's conformance claim extends to the agent-scoped relations, and
  is checked mechanically rather than described.
- A future upstream release that adds `dea:Agent` to the target types of
  `dea:specializes` would let this link be expressed as a core specialisation.
  The model records that migration path rather than hiding the constraint.


## Alternatives considered
- **Specialise `dea:Actor` only, and drop the agent semantics.** Rejected. The
  paper's bounded autonomy, delegation, escalation, skill and auditability
  requirements have no expression in the metamodel without the agent-scoped
  relations, so this would model the concept as a generic automated actor and
  lose the concept's distinguishing content.
- **Mint a parallel local vocabulary** for authority, oversight and escalation.
  Rejected. It would shadow canonical upstream relations with local ids that
  resolve to nothing upstream, which is the defect class this repository
  exists to remove.
- **Model the Digital Employee as a `dea:Agent` instance rather than a
  specialisation.** Rejected. `dea:Actor` remains the general side, and
  instance-level modelling would forfeit the organisational role, the
  reporting line and the accountability to a human that the paper requires.


## Evidence and references
- Upstream metamodel `technehub-labs/dea-metamodel` at tag `v1.0.0`,
  `metamodel/dea-metamodel.yaml`, sha256
  `1dbf8ac92193b24ae93cab52f362872324307014e14494dd3f3f71fa17e8d546`.
- Upstream agentic profile at `metamodel/profiles/agentic/agent.yaml`,
  `as_enterprise_actor.specializes: dea:Actor`.
- Upstream agentic profile rules: "Profiles may extend, specialize, add
  entities/relationships/classifications/constraints" and "Profiles MUST NOT
  redefine Core semantics".
- `scripts/probe_conformance.py` enforces this decision mechanically.

