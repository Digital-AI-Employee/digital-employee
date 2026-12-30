# ADR-DE-002 - Pinning the upstream OpenDEA metamodel release

- Status: Accepted
- Date: 2026-12-27
- Deciders: Emmanuel A. Otchere (requester), Enterprise Architect (analysis)
- Affects: the Digital Employee concept repository and its OpenDEA conformance

## Context

This repository's OpenDEA alignment is only meaningful if the upstream it
aligns to is a fixed, resolvable artefact. The previous pointer named a
version that does not exist.

## Analysis performed
The upstream tag list and tree were read directly.

- `gh api repos/technehub-labs/dea-metamodel/tags` returns `v1.0.0`,
  `v0.12.0`, `v0.11.0`, `v0.10.0`, `v0.9.0`, `v0.8.0`, `v0.7.0`, `v0.6.0`,
  `v0.1.0-draft` and `v0.1.0-alpha`. **There is no `v0.3.0` tag.** The
  previous pointer in `metamodel-pointer.yaml` named nothing.
- At tag `v1.0.0`, `metamodel/dea-metamodel.yaml` is present, 167057 bytes, and
  `VERSION` reads `1.0.0`.
- The branch head reports version `1.0.0` but carries 164 entities against the
  tag's 142, and the upstream changelog lists CR-MET-025 and CR-MET-026 as
  Unreleased. The head is therefore a moving target carrying unreleased work.
- Two upstream relationships this concept needs are in different states at the
  two points. `dea:fulfills` (the Actor-to-Role relation) exists only on the
  head, introduced by CR-MET-025 and marked Unreleased. `dea:measured-by` does
  not admit `dea:Actor` as a source at the tag.


## Decision
- The metamodel is pinned to the released tag `v1.0.0`, at commit
  `8da4ebf96f9855a1a1571952f225aaba36951183`, with the verified path
  `metamodel/dea-metamodel.yaml` and the file's sha256 recorded in
  `upstream-pin.yaml`. A conformance run therefore resolves to the same
  bytes every time.
- The compatibility range is held separately from the pin, as
  `compatibility.metamodel_version: "^1.0.0"`, so that the pin states what the
  repository was verified against and the range states what a consumer may
  rely on. Widening the range requires re-running the probe.
- The model binds the canonical Actor-to-Role relation `dea:responsible-for`,
  because that is the relation that exists at this release. The binding carries
  a note that `dea:fulfills` is the semantically preferred relation and should
  be adopted when the upstream next publishes a release containing CR-MET-025.
- The upstream metamodel is fetched at the pinned tag by the conformance
  script and cached locally, so the check is reproducible and re-runnable
  offline.


## Consequences
- Conformance results are reproducible, and a reader can re-derive every
  binding from the pinned bytes.
- The repository's claims about the upstream are precisely scoped: they hold
  against `v1.0.0`, and the pointer says so.
- One binding is provisional by construction and is marked as such in the
  model: the Actor-to-Role relation will change when the upstream publishes a
  release containing CR-MET-025.


## Alternatives considered
- **Pin the branch head.** Rejected. The head carries unreleased changes under
  a version number already used by a released tag, so two different artefacts
  would present as the same version. Conformance results would not be
  reproducible and a future release could silently change the meaning of an
  existing assertion.
- **Pin the newest tag that contains CR-MET-025.** Rejected. No such tag
  exists; CR-MET-025 is Unreleased.
- **Keep a compatibility range as the primary pin.** Rejected. A range such as
  `^0.3.0` resolves to no artefact and is exactly the defect this decision
  removes. The range is retained, but only alongside a concrete pin.


## Evidence and references
- `gh api repos/technehub-labs/dea-metamodel/tags`
- `gh api repos/technehub-labs/dea-metamodel/contents/metamodel/dea-metamodel.yaml?ref=v1.0.0`
- `gh api repos/technehub-labs/dea-metamodel/contents/VERSION?ref=v1.0.0`
- Upstream `CHANGELOG.md`, sections "CR-MET-025" and "CR-MET-026", both under
  the `Unreleased` heading.
- `upstream-pin.yaml` in this repository (the allocation projection
  remains in `metamodel-pointer.yaml`).
