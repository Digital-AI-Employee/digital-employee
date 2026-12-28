# Hypotheses - The Digital Employee

A hypothesis is a candidate answer to a research question, stated so that it
can be wrong. A hypothesis that has never been contradicted is a position, not
a hypothesis.

Hypotheses here are non-normative. A supported hypothesis does not change the
specification. It proposes a change request. See
[../DECISIONS.md](../DECISIONS.md).

## The hypothesis template

Every hypothesis file uses this shape.

```
# H-NNN - <short title>

## Hypothesis

<a single falsifiable statement>

## Status

proposed

## Confidence

<low | medium | high>

## Supporting evidence

<bulleted, each bullet citing something actually established in the
repository's own seeded specification or in the source paper>

## Contradicting evidence

<bulleted, or the single line 'None identified.'>

## Implications

<what changes in the model or specification if this holds>

## Change Request

<state 'Not yet required.' or name the CR that would be raised>

## Related

<links to question ids and experiment ids>
```

Field notes:

- **Hypothesis.** Exactly one falsifiable statement. If it contains "and",
  it is usually two hypotheses. It should be possible to name what observation
  would refute it.
- **Status.** One of the vocabulary values below.
- **Confidence.** The programme's confidence that the statement survives
  contact with evidence. It is a judgement about the state of the register, not
  a probability.
- **Supporting evidence.** Each bullet cites something the repository already
  establishes, by artefact or section, or an entry in the
  [evidence register](../evidence/README.md). Speculation is not evidence and
  belongs in the hypothesis statement itself, not in this section.
- **Contradicting evidence.** Recorded with the same rigour as supporting
  evidence. "None identified." is an acceptable entry, and it is a statement
  that the register has not yet been tested against the claim, not that the
  claim is safe.
- **Implications.** What would change in the model, the schemas, the forms,
  the catalog or the specification if the hypothesis holds.
- **Change Request.** Either "Not yet required.", or the identifier of the
  change request that the hypothesis would become.
- **Related.** Links to the questions it answers and the experiments that
  bear on it.

## Status vocabulary

| Status | Meaning | What is required to leave it |
|---|---|---|
| proposed | Newly stated, not yet investigated | An investigation, an experiment, or registered evidence |
| under-investigation | Actively being tested | A running experiment, or evidence gathered against it |
| supported | Evidence bears on it and does not contradict it | At least one registered evidence entry or a completed experiment that bears on it |
| challenged | Evidence materially weakens it | A registered evidence entry or completed experiment that contradicts it |
| refuted | Evidence settles it against the statement | A completed experiment or registered evidence that resolves it |
| retired | Superseded, or the question it answered no longer stands | A replacement hypothesis, or a note explaining why it no longer applies |

Two rules on movement through the vocabulary:

- A hypothesis moves from proposed to supported only on evidence, never on
  argument. The supporting evidence section must name the evidence entry or
  the experiment that carried it.
- Status is a claim about the evidence register, and the register is public.
  A hypothesis marked supported with no supporting evidence entry is a defect.

## Numbering

`H-NNN` where `NNN` is a zero-padded sequence starting at `001`. Numbers are
never reused. A retired hypothesis keeps its number and points at its
successor.

## Seeded hypothesis index

| ID | Statement in brief | Status | Confidence | Primary questions |
|---|---|---|---|---|
| [H-001](H-001.md) | The six hallmarks are jointly sufficient as an inclusion test | proposed | medium | [Q-001](../questions/Q-001.md), [Q-002](../questions/Q-002.md), [Q-011](../questions/Q-011.md) |
| [H-002](H-002.md) | A Digital Employee is best modelled as an actor and agent subtype, not a new primitive | proposed | medium | [Q-006](../questions/Q-006.md), [Q-010](../questions/Q-010.md) |
| [H-003](H-003.md) | Autonomy is better modelled as a policy over risk and reversibility than as tiers | proposed | medium | [Q-003](../questions/Q-003.md), [Q-004](../questions/Q-004.md), [Q-009](../questions/Q-009.md) |
| [H-004](H-004.md) | DECU is a sound capacity currency across task types | proposed | low | [Q-007](../questions/Q-007.md), [Q-008](../questions/Q-008.md) |
| [H-005](H-005.md) | The role taxonomy generalises beyond the six seeded categories | proposed | low | [Q-001](../questions/Q-001.md), [Q-006](../questions/Q-006.md), [Q-011](../questions/Q-011.md) |
| [H-006](H-006.md) | Accountability must be modelled as bidirectional | proposed | medium | [Q-002](../questions/Q-002.md), [Q-004](../questions/Q-004.md), [Q-009](../questions/Q-009.md) |
| [H-007](H-007.md) | Measurement belongs to the digital employee, not to the capability it supports | proposed | medium | [Q-005](../questions/Q-005.md), [Q-007](../questions/Q-007.md), [Q-012](../questions/Q-012.md) |
| [H-008](H-008.md) | The concept requires a new organizational unit type | proposed | low | [Q-010](../questions/Q-010.md), [Q-012](../questions/Q-012.md) |
