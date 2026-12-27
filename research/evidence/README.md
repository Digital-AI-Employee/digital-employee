# Evidence Register - The Digital Employee

The evidence register records what the programme actually holds, and what it
does not. It exists so that the confidence stated in a hypothesis can be
audited against a source rather than taken on trust.

## What counts as evidence

Evidence is material that bears on a hypothesis or a question and that can be
checked by someone else. Four kinds qualify:

- A published external source, named with its date and its method.
- Internal measured data produced by the organisation or the programme, with
  the measurement method recorded.
- An internal artefact whose construction has been verified, for example a
  machine-readable asset checked by the repository validators.
- A reasoned assertion with no measurement, recorded explicitly as such so
  that it is never mistaken for something stronger.

Three things do not count as evidence, however plausible:

- The programme's own opinion, which belongs in a hypothesis.
- A vendor or analyst claim repeated without its method, which can be
  registered as a grade C entry but cannot carry a hypothesis on its own.
- A figure asserted without a source, which is not admissible at all.

## Grading

| Grade | Meaning |
|---|---|
| A | Peer-reviewed work, or a published standard, independent of the programme |
| B | Internal measured data, or an internal artefact whose construction has been verified |
| C | Single-source vendor or analyst claim, or a single authored source |
| D | Reasoned assertion with no measurement |

The grade describes the strength of the evidence, not the importance of the
claim. A grade D entry can be the most important thing in the register and
still be a grade D entry.

Two rules on grading:

- A source that is graded C or D cannot, on its own, move a hypothesis to
  supported.
- A grade B entry produced by the repository's own validators establishes
  internal consistency and fidelity to the source. It does not establish
  external validity. The distinction is recorded in the Notes section of each
  entry.

## How evidence is cited

Every entry uses this shape.

```
# EV-NNN - <title>

## Source

<description of the source, its date, and its kind>

## Method

<how the content was obtained and what was checked>

## Grading

<A | B | C | D>

## Bears on

<links to question ids and hypothesis ids>

## Notes

<what the evidence does and does not establish>
```

The citation convention in prose is the entry identifier, for example
`EV-001`, used without a number or a footnote marker. A claim in a hypothesis
or an experiment that rests on evidence names the entry it rests on.

## The current state of the register

**The register is effectively empty of independent external evidence, and that
is an honest register rather than an oversight.**

At the time of writing the register holds four entries. All four are internal
to this repository or internal to the source document the repository was
distilled from:

- [EV-001](EV-001.md), the source paper from which the concept was distilled.
  Grade C: a single authored source, with its empirical claims reported
  rather than independently verified here.
- [EV-002](EV-002.md), the repository's own distilled specification.
  Grade B: internally verified material, faithful to the source.
- [EV-003](EV-003.md), the machine-readable DNA test. Grade B: internally
  verified material whose construction is checked by the repository
  validators.
- [EV-004](EV-004.md), the metrics model and its calculator. Grade B:
  internally verified material.

What this means plainly:

- The programme has gathered **no grade A evidence**. There is no peer-reviewed
  work and no published standard in the register.
- The programme has gathered **no independently measured deployment data**.
  Every internal measurement in the register concerns the repository's own
  artefacts, not the behaviour of a digital employee in an organization.
- Every hypothesis is therefore at `proposed`, and the confidence recorded
  against each one reflects that the evidence register cannot yet settle it.
- The specifications' empirical claims, including the productivity, spending
  and pilot figures the source reports, remain **reported claims of the
  source**, not findings of this programme. They are not registered as
  evidence in their own right here, and nothing in this directory should be
  read as confirming them.

Closing that gap is the programme's first substantive task. Registering
external evidence is one of the four contribution types described in
[../README.md](../README.md).

## Numbering

`EV-NNN` where `NNN` is a zero-padded sequence starting at `001`. Numbers are
never reused. A superseded entry is marked as such and points at its
successor.
