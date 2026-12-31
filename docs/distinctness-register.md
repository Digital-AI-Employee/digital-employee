# Distinctness Register

The argument that the Digital Employee is not a duplicate of anything already
catalogued, and that the six role categories are not duplicates of upstream
roles.

A distinctness register exists because a catalogue that cannot say what it is
*not* cannot be trusted. The failure it prevents is the quiet one: a record
admitted because it seemed reasonable, later found to restate something the
upstream catalogue already holds, and referenced by consumers who believed
there were two distinct things.

---

## 1. The Digital Employee against `dea:Agent`

| | `dea:Agent` (upstream) | Digital Employee (this catalogue) |
|---|---|---|
| Nature | An autonomous agent: authority, policy boundary, goals, state, memory, decision mechanism, actions, observability | An agent in an employment relation: the same machinery, plus duty, delegated authority, accountability to a principal, standing organisational identity, and a governed service lifecycle |
| Who is accountable | The deploying organisation | A named human principal, and through that principal the organisational unit |
| Purpose | To accomplish goals | To discharge a role, with duties and exclusions |
| Persistence | Bounded by the deployment | Standing: holds an organisational identity across changes of task and of agent instance |
| Authority source | Own configuration | Delegation from the principal, revocable, with stated conditions and duration |
| Oversight | Optional monitoring | Required, with a named pattern, frequency and escalation path |
| Deontic status | None | Employee: obligation, not merely capability |

**The distinction is the employment relation, not the autonomy.** The upstream
`dea:Agent` already carries authority, policy, oversight and escalation. What
it does not carry is the *obligation to a principal* that makes an agent an
employee rather than a contractor performing a service. An agent that is
deployed to optimise a metric and an employee who is accountable to a person
for a role are different things, and the difference is deontic rather than
functional.

**Consequence for the model.** The Digital Employee is modelled as a
specialisation of `dea:Actor` with `actor_type: ai-agent`, and the agent-level
deontic capability is carried by a refinement to `dea:Agent`. The actor-only
subtype could not carry authority, oversight, escalation or skill, because the
upstream metamodel places those on `dea:Agent`. The refinement is load-bearing,
not decorative.

## 2. The Digital Employee against `dea:DigitalIdentity`

A digital identity is an identity: a credential, a set of claims, a
representable actor in an access-control system. It answers "who is this in
the system".

A Digital Employee answers a different question: "what is this, in the
organisation, and what is it answerable for". It holds an identity, but it is
not an identity. The digital identity is one attribute of the Digital
Employee, expressed in the digital identity catalogue.

## 3. The Digital Employee against the upstream `ai-agent` actor type

The upstream `actor_type` enum is `human`, `team`, `system`, `ai-agent`,
`hybrid`. The Digital Employee is **not** a new actor type. It is an
`ai-agent` actor, further specified.

The upstream catalogue already holds one `ai-agent` record,
`actors:actor-conformance-review-agent-svhhwu`. That record and the Digital
Employee differ as follows:

| | Upstream `ai-agent` record | Digital Employee |
|---|---|---|
| Scope | One actor record | A concept with a generalisation: the class of actors that satisfy the definition |
| Role | The record names one actor | The Digital Employee holds a role from the role catalogue |
| Employment | Not asserted | Asserted: duty, delegated authority, accountability, oversight |
| Organisational identity | Not asserted | Asserted: persistent, standing, attributable to a unit |

The upstream record is an instance of the concept. The concept is not an
instance of the upstream record.

## 4. The six role categories against upstream roles

The six role categories are **not** asserted to be upstream `dea:Role`
records, and no upstream role mapping is claimed for any of them. The source
specification's Appendix A gives role **categories**, not enterprise role
records: they classify the kinds of work a Digital Employee may do, and the
example roles it lists are illustrative.

The upstream role catalogue holds 1,252 canonical enterprise role records,
named after responsibilities that recur in enterprises. A Digital Employee role
category is a different thing: a class of work performed by a non-human
employee.

| Category | Nearest upstream role family | Why distinct |
|---|---|---|
| Information Worker | The analyst family | The upstream analyst is a human organisational role with a career path and a position. The category names the work, not the worker. |
| Process Coordinator | Operations coordinator family | The upstream role coordinates human work within a function. The category covers coordination performed by an agent within a process, with escalation as a first-class outcome. |
| Customer Interface | Service-desk and customer-operations families | The upstream roles serve customers as human employees. The category covers the customer-facing role of a Digital Employee, whose deontic standing is employment rather than service provision. |
| Knowledge Specialist | Knowledge and research roles | The upstream role is a human specialism with a body of knowledge. The category names the specialism as a Digital Employee role, with the accountability lying elsewhere. |
| Decision Support | Analyst and advisory roles | The upstream role advises a human decision-maker. The category covers the Digital Employee role that assembles decision material, which may itself be advisory or may execute within delegated authority. |
| Creative Partner | Design and content roles | The upstream role designs for a human team. The category covers the collaborative generation role, which is defined by its interaction mode as much as by its output. |

**The honest position.** This is a preliminary sweep against families, not
against specific records, and it is not the owning catalogue's sweep. If a
Digital Employee role category is found to duplicate a specific upstream
record, the resolution is to reference the upstream record and drop the local
one, or to contribute the category upstream for admission under that
catalogue's method. It is not to hold both.

## 5. What would falsify this register

- A Digital Employee instance that cannot be distinguished from an upstream
  `ai-agent` record by anything other than the assertion that it is.
- A role category whose duties, authority and accountability match a named
  upstream record.
- A Digital Employee that holds no role and answers to no principal, which
  would place it in `dea:Agent` alone.

## 6. Status

| Subject | Position | Evidence |
|---|---|---|
| Digital Employee against `dea:Agent` | Distinct | Upstream metamodel at the pinned release; `dea:Agent` carries no obligation-to-principal construct |
| Digital Employee against `dea:DigitalIdentity` | Distinct | Upstream metamodel at the pinned release |
| Digital Employee against upstream `ai-agent` | Instance and concept; distinct | Upstream actors catalogue, 9 records, one `ai-agent` |
| Six role categories against upstream roles | Distinct as categories; no upstream mapping claimed | Source Appendix A taxonomy; upstream roles catalogue, 1,252 records |
