# Research Questions - The Digital Employee

A research question is an open problem that the concept must answer before it
can be relied on, procured, or regulated. A question is not a task list. It is
a statement of what is not yet known and why the answer matters.

Questions here are non-normative. A question may imply that the specification is
wrong. It does not change it. See [../DECISIONS.md](../DECISIONS.md).

## The question template

Every question file uses this shape.

```
# Q-NNN - <short title>

## Question

<the question, one or two sentences>

## Why it matters

<what turns on the answer for the concept>

## Current state of knowledge

<what the seeded specification already establishes, and what it leaves open>

## What would settle it

<the evidence or test that would resolve it>

## Related

<links to hypothesis ids and experiment ids>
```

Field notes:

- **Question.** One or two sentences, phrased so that an answer could be
  given. If it cannot be answered, it is a topic, not a question.
- **Why it matters.** What changes in the specification, the model, the
  business case, or the governance position depending on the answer. A
  question whose answer changes nothing is not worth tracking.
- **Current state of knowledge.** Name what the repository already settles,
  and name the gap precisely. Cite the artefact, the section, or the evidence
  entry that settles each part.
- **What would settle it.** Name the evidence, measurement, or experiment that
  would resolve the question, and say what would count as an answer in each
  direction. This section is what links a question to
  [an experiment](../experiments/README.md).
- **Related.** Links to the hypotheses that bear on the question and to the
  experiments that bear on it.

## Numbering

`Q-NNN` where `NNN` is a zero-padded sequence starting at `001`. Numbers are
never reused. A question that is closed keeps its number; a reframed question
takes a new number and links back to the old one.

## Status

A question file states its status in its text. The vocabulary is defined in
[../README.md](../README.md): open, answered, closed.

## Seeded question index

| ID | Title | Theme | Primary hypotheses | Experiments |
|---|---|---|---|---|
| [Q-001](Q-001.md) | Does the six-hallmark screen separate in practice? | Conceptual boundary | [H-001](../hypotheses/H-001.md), [H-005](../hypotheses/H-005.md) | [E-001](../experiments/E-001.md) |
| [Q-002](Q-002.md) | Which employee obligations transfer to a digital employee? | Relationship to the human employee | [H-001](../hypotheses/H-001.md), [H-006](../hypotheses/H-006.md) | [E-001](../experiments/E-001.md) |
| [Q-003](Q-003.md) | Does the employment lifecycle transfer without distortion? | Organizational lifecycle | [H-003](../hypotheses/H-003.md) | [E-004](../experiments/E-004.md) |
| [Q-004](Q-004.md) | Is autonomy a tier or a per-action judgement? | Autonomy, authority, accountability | [H-003](../hypotheses/H-003.md), [H-006](../hypotheses/H-006.md) | [E-004](../experiments/E-004.md) |
| [Q-005](Q-005.md) | On what basis is work allocated between humans and digital employees? | Capability and process allocation | [H-007](../hypotheses/H-007.md) | [E-002](../experiments/E-002.md) |
| [Q-006](Q-006.md) | Are the six role categories sufficient to compose real roles? | Role and skill composition | [H-005](../hypotheses/H-005.md), [H-002](../hypotheses/H-002.md) | [E-003](../experiments/E-003.md) |
| [Q-007](Q-007.md) | Is DECU a sound currency across task types? | Measurement and economic value | [H-004](../hypotheses/H-004.md), [H-007](../hypotheses/H-007.md) | [E-002](../experiments/E-002.md) |
| [Q-008](Q-008.md) | Does the buy-versus-hire framing survive full-cost economics? | Procurement and business case | [H-004](../hypotheses/H-004.md) | [E-002](../experiments/E-002.md) |
| [Q-009](Q-009.md) | How does accountability resolve across organizational boundaries? | Governance, regulation, redress | [H-006](../hypotheses/H-006.md), [H-003](../hypotheses/H-003.md) | [E-004](../experiments/E-004.md) |
| [Q-010](Q-010.md) | Does the extension interoperate with enterprise architecture? | Interoperability | [H-002](../hypotheses/H-002.md), [H-008](../hypotheses/H-008.md) | [E-003](../experiments/E-003.md) |
| [Q-011](Q-011.md) | Does the feedback loop improve the work, and how is drift detected? | Learning and continuous improvement | [H-001](../hypotheses/H-001.md), [H-005](../hypotheses/H-005.md) | [E-001](../experiments/E-001.md) |
| [Q-012](Q-012.md) | What governs portfolio decisions and decommissioning? | Scaling and portfolio management | [H-008](../hypotheses/H-008.md), [H-007](../hypotheses/H-007.md) | [E-002](../experiments/E-002.md) |
