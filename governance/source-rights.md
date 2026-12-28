# Source rights and attribution

This repository is an independent distillation and extension of a published
source document. This file records what is published here, what is not, and on
what basis, so the position can be audited and revisited.

## What is published here

- The distilled specification, which is this repository's own authored work. It
  renders the source's concepts, structure, definitions, tables, formulae and
  criteria, with the source cited in each section.
- Twelve figure renderings, each with recorded provenance in
  `assets/figures/manifest.yaml`: figure number, caption, source page,
  extraction method and verification method.
- The model, schemas, forms, catalog, templates and research programme, all of
  which are this repository's own work.

## What is not published here

- The source document itself, in binary or extracted form.

## Why

The source is a published deliverable of a standards development programme.
Its redistribution terms and its embargo status have not been established, and
publishing an artefact whose terms are unknown is not acceptable for a
repository presented as authoritative. The standards-body embargo recorded in
`language-rules.md` applies to every artefact in this repository: the
sponsoring body's name and document codes are not reproduced, and open
standards substitutes are named instead.

The repository's authority does not depend on redistributing the source. It
depends on the fidelity of the distillation and on mechanically verified
conformance. The traceability records let a reader who holds the source verify
both, independently, without this repository distributing it.

## Verification a reader can perform

- Claim to source page: `docs/traceability/source-fidelity.yaml`.
- Figure to source page: `assets/figures/manifest.yaml`.
- Model to upstream metamodel: `docs/traceability/opendea-conformance.yaml`,
  checked by `scripts/probe_conformance.py`.

## If the rights position changes

Adding the source document to this repository is a separable change. It does
not touch the model, the specification or the conformance machinery, and it
would be raised and recorded as a change request in the ordinary way.

## Decision record

`docs/decisions/ADR-DE-005.md`.
