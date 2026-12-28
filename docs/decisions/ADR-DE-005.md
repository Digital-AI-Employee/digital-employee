# ADR-DE-005 - Publication of the source document and attribution

- Status: Accepted
- Date: 2026-12-27
- Deciders: Emmanuel A. Otchere (requester), Enterprise Architect (analysis)
- Affects: the Digital Employee concept repository and its OpenDEA conformance

## Context

The source document is a published deliverable of a standards development
programme. The repository already applies a standards-body embargo in
`governance/language-rules.md`, and the binary source PDF has not been
committed. The question is what the repository does publish, and under what
terms.


## Decision
- The binary source PDF is NOT committed to this repository. Its licence and
  its embargo status have not been established, and publishing an artefact
  whose redistribution terms are unknown is not acceptable for a repository
  presented as authoritative.
- The distilled specification IS published, because it is this repository's own
  authored work: a faithful rendering of the source's concepts, structure,
  definitions, tables, formulae and criteria, with the source cited in each
  section.
- Every figure is published as a rendering with full provenance: figure number,
  caption, source page, extraction method and render resolution, recorded in
  `assets/figures/manifest.yaml` and cross-checked against the source's own
  caption-to-page mapping and embedded-raster inventory.
- The embargo in `governance/language-rules.md` continues to apply to every
  artefact in the repository: the sponsoring body's name and document codes are
  not reproduced, and open standards substitutes are named instead.
- The rights position is recorded in `governance/source-rights.md` so the
  decision and its basis are auditable and so a future change request can
  revisit it with evidence.


## Consequences
- The repository's authority rests on the fidelity of the distillation and on
  mechanically verified conformance, not on redistribution of the source.
- If the rights position is later established, adding the source PDF becomes a
  separable change that does not disturb the model, the specification or the
  conformance machinery.
- The provenance records mean a reader can independently verify that each
  figure and each load-bearing claim in the repository corresponds to the
  source, without the repository distributing the source itself.


## Alternatives considered
- **Commit the source PDF.** Rejected. Redistribution terms are not
  established, and the repository states its own embargo rules.
- **Publish the specification without recording figure provenance.**
  Rejected. Undocumented provenance is what makes a distillation uncheckable,
  and the whole point of this repository is that its assertions can be
  verified.
- **Publish nothing and keep the work private.** Rejected. The concept is
  meant to be an authoritative public work and a research seed; withholding it
  defeats the purpose.


## Evidence and references
- `governance/language-rules.md`, standards-body embargo section.
- Source paper administrative appendix, section 13, version history and
  acknowledgements.
- `assets/figures/manifest.yaml` and `docs/traceability/source-fidelity.yaml`.

