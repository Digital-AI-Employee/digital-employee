# Experiments - The Digital Employee

An experiment is a bounded test of a hypothesis. Its purpose is to allow the
hypothesis to fail. An experiment that cannot fail is not an experiment, and an
experiment with no declared failure criteria has not been designed.

Experiments here are non-normative. An experiment may not silently change
normative content. See [../DECISIONS.md](../DECISIONS.md).

## The experiment template

Every experiment file uses this shape.

```
# E-NNN - <short title>

## Hypothesis under test

<H-NNN>

## Bounded scope

<what is in the test, and the explicit boundary>

## Method

<how it will be run>

## Success criteria

<bulleted, observable>

## Failure criteria

<bulleted, observable>

## Duration bound

<a stated bound>

## Out of scope

<bulleted>

## Findings

Pending.

## Decision

Pending.
```

Field notes:

- **Hypothesis under test.** The identifier of the hypothesis. An experiment
  may name a second hypothesis whose viability depends on the first.
- **Bounded scope.** What is inside the test, and the explicit boundary. The
  boundary is the part that matters: an experiment that could run forever
  against any population has no result.
- **Method.** How it is run, in enough detail that someone else could run it
  and get comparable observations.
- **Success criteria.** Observable conditions, each of which is either met or
  not. They describe the hypothesis surviving, not the participants being
  happy.
- **Failure criteria.** Observable conditions under which the hypothesis is
  contradicted or the test is void. Every experiment must state at least one.
- **Duration bound.** A stated bound on time, on sample size, or on both. An
  experiment that exceeds its bound reports what it had when the bound was
  reached.
- **Out of scope.** What the experiment deliberately does not test. This
  section protects the finding from being over-read.
- **Findings.** The observation. Starts as `Pending.`
- **Decision.** What the programme does next, in terms of the hypothesis
  status and any change request raised. Starts as `Pending.`

## Standing rules

- **An experiment may not silently change normative content.** If an
  experiment produces a result that implies the specification, the model, the
  schemas, the forms, the catalog or the DNA test should change, that result
  is recorded here and then raised as a change request under
  [`change-requests/`](../../change-requests/README.md). The experiment file
  itself edits nothing normative.
- **Findings and decision are separate.** Findings record what was observed.
  The decision records what the programme does about it. A decision that
  changes the hypothesis status must say which evidence carried it.
- **The criteria are set before the run.** Success and failure criteria are
  written when the experiment is designed. Moving them after the observation
  invalidates the test and the experiment file says so.
- **A bounded sample is reported as a bounded sample.** A pilot that ran with
  three deployments says three, and its conclusions are scoped accordingly.
- **Negative and inconclusive results are recorded.** An experiment that
  produced no result reports the obstruction, not silence.
- **No external claim is introduced by the experiment.** If an experiment
  uncovers a market figure, a regulatory fact, or a vendor claim, it is
  registered as an evidence entry before it is used to support anything.

## Status

Planned, running, complete, halted. The vocabulary is defined in
[../README.md](../README.md).

## Numbering

`E-NNN` where `NNN` is a zero-padded sequence starting at `001`. Numbers are
never reused.

## Seeded experiment index

| ID | Title | Tests | Status |
|---|---|---|---|
| [E-001](E-001.md) | Six-hallmark screen against real deployments | [H-001](../hypotheses/H-001.md) | planned |
| [E-002](E-002.md) | DECU capacity planning in mixed human-digital teams | [H-004](../hypotheses/H-004.md), [H-007](../hypotheses/H-007.md) | planned |
| [E-003](E-003.md) | The six role categories against deployed digital employees | [H-005](../hypotheses/H-005.md), [H-002](../hypotheses/H-002.md) | planned |
| [E-004](E-004.md) | Accountability chain under delegated authority across boundaries | [H-006](../hypotheses/H-006.md), [H-003](../hypotheses/H-003.md) | planned |
