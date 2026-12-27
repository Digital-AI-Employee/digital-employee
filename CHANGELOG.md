# Changelog

All notable changes to this repository are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning follows
the release naming in the repository's own task register.

## [0.3.0] - 2026-12-27

The conformance release. The v0.2.0 model asserted OpenDEA relationships that
did not resolve upstream, and the repository could not detect it: the local
validator proved well-formedness, never conformance. This release corrects the
bindings and adds the machinery that makes conformance mechanically checkable.

### Added

- `scripts/probe_conformance.py`: a re-runnable conformance probe that reads
  the upstream metamodel's entity and relationship tables and checks entity
  resolution, relationship admissibility and direction, specialisation chain
  legality and path admissibility. It reports zero defects on the model as it
  stands.
- `model/relationships.yaml`: the single binding table, naming the canonical
  upstream relationship for every Digital Employee relation, with the
  direction and, where a relation had to be expressed as a path, the reason.
- `profiles/digital-employee/profile.yaml`: the local profile over the
  upstream agentic profile, carrying the agent refinement.
- `docs/decisions/ADR-DE-001.md` to `ADR-DE-005.md`: the architecture decision
  records for entity placement, the metamodel pin, the role taxonomy, the
  Definition wording, and source rights and attribution.
- `docs/traceability/source-fidelity.yaml`: every specification section mapped
  to its source location, with its load-bearing items named.
- `docs/traceability/opendea-conformance.yaml`: the resolved bindings, the
  two-hop paths with their reasons, the upstream catalogue population, and five
  findings intended to be raised with the upstream metamodel programme.
- `assets/figures/manifest.yaml`: provenance for all twelve figures, recording
  the source page, the extraction method and the verification method for each.
- `model/forms/instance.form.yaml`: the instance registration form, covering
  identity, the six hallmarks, organisational placement, authority and policy,
  oversight and escalation, capability, measurement and governance.
- `research/`: the research programme, with twelve questions, eight
  hypotheses, four bounded experiments and an evidence register. Non-normative.
- `examples/hybrid-team/`: a worked example instance with its charter, business
  case and KPI dashboard, validating against the JSON Schema.
- `governance/source-rights.md`: what is published, what is not, and on what
  basis.
- A CI job that resolves the pinned upstream metamodel, verifies its
  checksum, and runs the conformance probe against the model.

### Changed

- The nine locally minted relationships in the model were replaced with
  canonical upstream relationship ids in the canonical direction. Six were
  direction-inverted or differently named, one targeted `dea:Metric`, which
  does not exist upstream, and two had no canonical counterpart. Three
  relations the paper asserts are now recorded as explicit two-hop paths.
- `metamodel-pointer.yaml` now pins a released upstream tag, a commit, a
  verified path and the file's checksum, with the compatibility range held
  separately. The previous pointer named `v0.3.0`, which is not an upstream
  tag and resolved to nothing.
- The JSON Schema now admits canonical relationship ids, records the
  direction of each relation, and distinguishes a verified target from one the
  upstream catalogue has not yet published.
- The six role categories are held as a local concept type rather than being
  presented as upstream role records.
- `scripts/validate.py` grew from 52 checks to 125, adding example-instance
  conformance, figure-manifest coverage, traceability coverage and
  pin-agreement gates.

### Fixed

- The probe's specialisation direction check was inverted relative to the
  upstream definition of `dea:specializes` and was corrected against upstream's
  own assertion that `dea:Agent` specialises `dea:Actor`.
- An audit pass reported two source items as missing from the distillation. On
  re-check both were present, the audit search having used wording that did not
  match the repository's own headings. The false positive is recorded rather
  than silently dropped.

### Closed

- CR-DE-001, the Definition wording divergence, closed by ADR-DE-004.

### Open

- CR-DE-002, the conformance correction that this release implements.
