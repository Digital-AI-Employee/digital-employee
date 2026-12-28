# ADR-DE-004 - Wording of the authoritative Definition

- Status: Accepted
- Date: 2026-12-27
- Deciders: Emmanuel A. Otchere (requester), Enterprise Architect (analysis)
- Affects: the Digital Employee concept repository and its OpenDEA conformance

## Context

CR-DE-001 records a divergence between the source paper's Definition sentence
and the rendering this repository carries.


## Decision
- The repository's rendering is confirmed as the authoritative wording: an
  AI-enabled, organizationally integrated non-human agent with sustained
  operational identity, governed role clarity, and auditable decision rights
  that augments and extends human employee capability while maintaining
  transparent accountability within enterprise governance frameworks.
- CR-DE-001 is closed by this decision, with the ruling recorded in the change
  request file itself.
- The change is recorded rather than made silently: the specification file, the
  model file and the README all carry the same wording, and the provenance is
  the source paper's own intent rather than its typographical error.


## Consequences
- The Definition remains changeable only by change request, and this closure
  is itself recorded as one, so the audit trail shows the wording was ratified
  rather than assumed.
- No other normative content is affected. The model already carried the
  corrected rendering, so this decision brings the specification into line with
  the model and closes an open item rather than creating a new one.


## Alternatives considered
- **Adopt the source text verbatim, including the typographical error.**
  Rejected. A definition that reads as broken grammar would be quoted,
  referenced and rendered into derived artefacts, and the error carries no
  semantic intent.


## Evidence and references
- `change-requests/CR-DE-001.md` in this repository.
- Source paper section 4.1, "The Definition".
- `docs/specification/specification-section-04-defining-digital-employee.md`.
- `model/digital-employee.yaml`.

