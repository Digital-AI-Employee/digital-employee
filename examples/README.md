# Examples - Digital Employee

Everything in this directory is **non-normative**. Examples illustrate how the
model is instantiated; they carry no authority over the specification, and no
example may be cited as normative content.

## What is here

| Example | What it shows |
|---|---|
| `hybrid-team/` | A Digital Employee that triages inbound service requests, classifies them against published criteria, proposes a routing decision, and escalates where its authority does not extend. It is accompanied by the charter, business case and KPI dashboard that the forms in `model/forms/` define. |

## How to read an example

The instance file `hybrid-team/digital-employee.yaml` validates against
`model/schemas/digital-employee.schema.json`, and the repository validator
checks that it does.

Three things in the example are worth noticing, because they are where the
model's subtleties show.

**Relationship direction.** The upstream relation that makes a human
accountable for a Digital Employee runs from the human to the instance, not the
other way round. The same is true of delegation and of organisational
composition. The example therefore records `direction` on every relationship,
and three of its twelve relationships are inbound.

**Verification status.** Every relationship target in the example is a
placeholder identifier. The status field distinguishes three states:
`verified` for a target located and matched in an upstream catalogue,
`unverified` for a target the upstream catalogue has not yet published or that
has not yet been identified with confidence, and `proposed` for a target this
repository is asserting should exist. The example is honest about which is
which rather than presenting every reference as settled.

**Governance as a first-class part of the instance.** The instance carries an
authority, a policy, a human oversight arrangement, an escalation target and
an accountable human. These are not commentary on the instance; they are
bindings the instance cannot operate without, and the six hallmarks require
them.
