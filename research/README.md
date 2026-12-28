# Research Programme - The Digital Employee

## Purpose

This directory holds the research programme of the Digital Employee concept
repository. Its purpose is to keep the concept under pressure: to state the
questions the concept still has to answer, to put candidate answers in the form
of falsifiable hypotheses, to design the smallest experiments that would settle
those hypotheses, and to keep an honest register of the evidence currently in
hand.

The programme is deliberately separate from the specification. The specification
says what the Digital Employee is. The research programme asks whether that is
right, whether it holds up, and where it fails. Nothing in this directory
changes the specification.

The programme exists because the concept is early. It was distilled from a
single authored document (see [EV-001](evidence/EV-001.md)), and almost every
claim in it rests on that document rather than on measurement. The programme's
first job is to make that dependency visible and then to reduce it.

## How the programme relates to the normative repository

Everything under `research/` is NON-NORMATIVE.

- It may propose, challenge or refine the specification. It may record a
  conclusion that the current wording is wrong.
- It may not alter normative content. Normative content, meaning the
  authoritative Definition in
  [specification section 4.1](../docs/specification/specification-section-04-defining-digital-employee.md),
  the model, the schemas, the forms, the catalog entities and the DNA test,
  changes only through a change request raised under `change-requests/` and
  processed per
  [change-requests/README.md](../change-requests/README.md).
- A research artefact that implies a normative change names the change request
  it would become. It does not make the change. The path from a finding to a
  specification change is set out in [DECISIONS.md](DECISIONS.md).

The Definition is the settled point the programme argues against, not a
document under revision. Read the research against the current specification
in `docs/specification/`.

## Programme structure

| Directory | Holds | Artefact kind |
|---|---|---|
| `questions/` | Research questions the concept must answer | `Q-NNN` |
| `hypotheses/` | Falsifiable candidate answers to questions | `H-NNN` |
| `experiments/` | Bounded tests of a hypothesis | `E-NNN` |
| `evidence/` | Register of sources and internally verified material | `EV-NNN` |

[DECISIONS.md](DECISIONS.md) records how a research outcome reaches the
specification.

### How the artefact kinds relate

A question is an open problem. A hypothesis is a proposed answer to a
question, stated so that it can be wrong. An experiment is a bounded test of a
hypothesis with declared success and failure criteria. Evidence is material
that bears on a hypothesis or a question.

Each hypothesis names the question it answers. Each experiment names the
hypothesis it tests. Each evidence entry names the questions and hypotheses it
bears on. Ids are stable and are never reused. An artefact is superseded by
writing a new one and marking the old one, never by rewriting history in
place.

### Read in this order

1. [questions/README.md](questions/README.md) for what is unresolved.
2. [hypotheses/README.md](hypotheses/README.md) for the candidate answers
   currently on the table.
3. [experiments/README.md](experiments/README.md) for how those answers would
   be tested.
4. [evidence/README.md](evidence/README.md) for what is actually known, and
   what is not.

## How to contribute

Four kinds of contribution are accepted, at any stage of maturity.

1. **A question.** State a question the concept must answer but does not yet
   answer. A useful question is one whose answer would change something in the
   specification, the model, or the programme's stated confidence. File it as
   `questions/Q-NNN.md` using the template in
   [questions/README.md](questions/README.md).
2. **A hypothesis with evidence.** State one falsifiable claim and give the
   evidence bearing on it, including the evidence against it. File it as
   `hypotheses/H-NNN.md` using the template in
   [hypotheses/README.md](hypotheses/README.md). A hypothesis that has never
   been contradicted is a position, not a hypothesis.
3. **An experiment with a bounded scope and success criteria.** State what is
   inside the test, what is excluded, how it is run, and what counts as
   success and as failure. File it as `experiments/E-NNN.md` using the template
   in [experiments/README.md](experiments/README.md). An experiment that
   cannot fail is not an experiment.
4. **Evidence.** Register a source or a piece of internally verified material
   with its method and its grading. File it as `evidence/EV-NNN.md` using the
   template in [evidence/README.md](evidence/README.md).

Contribution rules:

- Separate what the repository establishes from what a contributor believes.
  Every claim in this directory should be traceable to a repository artefact
  or to a registered evidence entry.
- Do not assert figures that the repository does not hold. If a market or
  regulatory fact is needed, either register it as evidence or phrase the
  artefact as a question about that fact.
- Respect the repository language rules: no em dash, no en dash, no ellipsis
  glyph, no three-dot leader, and no embargoed standards-body names. See
  [governance/language-rules.md](../governance/language-rules.md).
- Do not edit files outside `research/` to make a research artefact work. A
  research artefact that needs a normative change says so and stops there.

## Status vocabulary

Questions:

| Status | Meaning |
|---|---|
| open | Live question, no accepted answer yet |
| answered | An accepted answer exists, recorded in the related hypotheses |
| closed | The question no longer needs an answer, for instance because it was reframed |

Hypotheses use the vocabulary defined in
[hypotheses/README.md](hypotheses/README.md): proposed, under-investigation,
supported, challenged, refuted, retired.

Experiments:

| Status | Meaning |
|---|---|
| planned | Designed, not started |
| running | In flight |
| complete | Finished, with findings and decision recorded |
| halted | Stopped before completion, with the reason recorded |

Evidence:

| Status | Meaning |
|---|---|
| registered | Entry carries a source, a method and a grading |
| superseded | A later entry replaces it |

An artefact that has not reached a terminal state can still be added. The
programme starts with proposals, not conclusions.

## Index of the seeded questions and hypotheses

### Questions

| ID | Title | Theme |
|---|---|---|
| [Q-001](questions/Q-001.md) | Does the six-hallmark screen separate in practice? | Conceptual boundary |
| [Q-002](questions/Q-002.md) | Which employee obligations transfer to a digital employee? | Relationship to the human employee |
| [Q-003](questions/Q-003.md) | Does the employment lifecycle transfer without distortion? | Organizational lifecycle |
| [Q-004](questions/Q-004.md) | Is autonomy a tier or a per-action judgement? | Autonomy, authority, accountability |
| [Q-005](questions/Q-005.md) | On what basis is work allocated between humans and digital employees? | Capability and process allocation |
| [Q-006](questions/Q-006.md) | Are the six role categories sufficient to compose real roles? | Role and skill composition |
| [Q-007](questions/Q-007.md) | Is DECU a sound currency across task types? | Measurement and economic value |
| [Q-008](questions/Q-008.md) | Does the buy-versus-hire framing survive full-cost economics? | Procurement and business case |
| [Q-009](questions/Q-009.md) | How does accountability resolve across organizational boundaries? | Governance, regulation, redress |
| [Q-010](questions/Q-010.md) | Does the extension interoperate with enterprise architecture? | Interoperability |
| [Q-011](questions/Q-011.md) | Does the feedback loop improve the work, and how is drift detected? | Learning and continuous improvement |
| [Q-012](questions/Q-012.md) | What governs portfolio decisions and decommissioning? | Scaling and portfolio management |

### Hypotheses

| ID | Statement in brief | Status | Confidence |
|---|---|---|---|
| [H-001](hypotheses/H-001.md) | The six hallmarks are jointly sufficient as an inclusion test | proposed | medium |
| [H-002](hypotheses/H-002.md) | A Digital Employee is best modelled as an actor and agent subtype, not a new primitive | proposed | medium |
| [H-003](hypotheses/H-003.md) | Autonomy is better modelled as a policy over risk and reversibility than as tiers | proposed | medium |
| [H-004](hypotheses/H-004.md) | DECU is a sound capacity currency across task types | proposed | low |
| [H-005](hypotheses/H-005.md) | The role taxonomy generalises beyond the six seeded categories | proposed | low |
| [H-006](hypotheses/H-006.md) | Accountability must be modelled as bidirectional | proposed | medium |
| [H-007](hypotheses/H-007.md) | Measurement belongs to the digital employee, not to the capability it supports | proposed | medium |
| [H-008](hypotheses/H-008.md) | The concept requires a new organizational unit type | proposed | low |

### Experiments

| ID | Tests | Status |
|---|---|---|
| [E-001](experiments/E-001.md) | [H-001](hypotheses/H-001.md) | planned |
| [E-002](experiments/E-002.md) | [H-004](hypotheses/H-004.md), [H-007](hypotheses/H-007.md) | planned |
| [E-003](experiments/E-003.md) | [H-005](hypotheses/H-005.md), [H-002](hypotheses/H-002.md) | planned |
| [E-004](experiments/E-004.md) | [H-006](hypotheses/H-006.md), [H-003](hypotheses/H-003.md) | planned |

### Evidence

| ID | Register entry | Grading |
|---|---|---|
| [EV-001](evidence/EV-001.md) | The source paper from which the concept was distilled | C |
| [EV-002](evidence/EV-002.md) | The repository's own distilled specification | B |
| [EV-003](evidence/EV-003.md) | The machine-readable DNA test | B |
| [EV-004](evidence/EV-004.md) | The metrics model and its calculator | B |

No independent external evidence has been gathered yet. That is recorded
plainly in [evidence/README.md](evidence/README.md) rather than concealed by
silence.
