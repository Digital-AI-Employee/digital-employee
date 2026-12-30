# Changelog

All notable changes to this repository are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Release status

No version in this file has been published as a release. The entries below
are pre-release milestones, marked `-alpha`. No tag has ever been cut on this
repository and no GitHub release has ever been created.

A release is cut only when the organisation-wide completeness gate passes for
all sixteen repositories of the `Digital-AI-Employee` organisation. The gate,
its seven criteria and the version scheme are specified in
[docs/release-policy.md](docs/release-policy.md). The first published release
will be `1.0.0`.

`CR-DE-003` annulled the `0.3.0`, `0.4.0` and `0.4.1` headings as releases.
Their content is retained.

## [Unreleased]

### Added

- `docs/release-policy.md`: the organisation release scheme and the
  seven-criterion completeness gate.
- `change-requests/CR-DE-003.md`: annulling the unreleased version headings
  and rebasing the version scheme.

## [0.4.1-alpha.0] - 2026-12-28

> Milestone. Not a published release: no tag was cut and no GitHub release
> was created. Annulled as a release by CR-DE-003.

The verification release. The eight seeded register tasks are verified by
executing a negative test against each and observing the gate fire; all 25
tasks in the machine-assets register now read `verified`.

### Added

- Role taxonomy gate (`scripts/validate.py` check 20): exactly the six
  Appendix A role categories, each held as `classification: local-concept-type`
  with `upstream_role_mapping: unverified`.

### Changed

- `scripts/validate.py` grew from 251 checks to 258.
- Register rows MA-N-001, MA-N-002, MA-N-003, MA-N-004, MA-N-005, MA-N-008,
  MA-N-009 and MA-N-012 move from `specified` or `built` to `verified`, with
  the negative-test evidence recorded in the register.

## [0.4.0-alpha.0] - 2026-12-28

> Milestone. Not a published release: no tag was cut and no GitHub release
> was created. Annulled as a release by CR-DE-003.

The machine-assets release. The two remaining normative assets and the six
automation assets of the task register land, each with a validator gate and an
executed negative test proving the gate fires.

### Added

- `model/policies/autonomy-supervision.yaml` (MA-N-010): the three autonomy
  tiers bound to the model's `de:autonomyTier` enum, tier assignment per
  action class, authority boundaries with graduation and revocation, the four
  escalation triggers of section 6.1.3, oversight patterns and the three
  feedback timescales. Cells the source leaves open are marked unresolved
  rather than invented.
- `model/liability-matrix.yaml` (MA-N-011): the three parties of section 9.1,
  the liability types, the failure modes each resolving to one party, the
  edge structure of Figure 6.0, and an explicit list of what the source does
  not settle.
- `scripts/ingest_specification.py` (MA-A-001): deterministic extraction of
  every specification table into `catalog/derived/tables/` with a coverage
  report. Prose is not read into entities; entity emission runs through
  `model/ingestion/table-mappings.yaml`, which ships with no active mappings.
- `scripts/generate_requisition.py` (MA-A-003): the hybrid requisition
  generator, with `model/forms/hybrid-requisition.form.yaml` and
  `model/stakeholder-map.yaml` rendering Figure 5.1 as nodes and edges.
- `scripts/generate_kpi_dashboard.py` (MA-A-004): KPI dashboard definitions
  from a Digital Employee instance, pairing the Appendix D names with the
  form's fields and binding only the metrics the repository defines.
- `scripts/build_docs.py` (MA-A-006): a zero-dependency static site build of
  the specification, the model and the catalog into `site/`, a gitignored
  build artefact checked for resolvable links.
- `scripts/instantiate_template.py` (MA-A-007): the template instantiator,
  with declared fill maps in `model/fill-maps/`. A form field carried by
  neither a slot nor a stated reason fails the build.
- `scripts/model_business_case.py` (MA-A-008): the business case modeller,
  computing DECU capacity by the formula in `model/metrics.yaml` with each
  factor checked against the range that file publishes, plus the CapEx to
  OpEx composition and the section 8.3 range checks.

### Changed

- `scripts/validate.py` grew from 179 checks to 251, adding gates for the
  autonomy policy, the liability matrix, ingestion currency, the hybrid
  requisition, the dashboard definition, the documentation build, template
  instantiation and the business case model. The example-schema check is now
  scoped to Digital Employee instances so other artefacts under `examples/`
  are checked by their own gates.

## [0.3.0-alpha.0] - 2026-12-27

> Milestone. Not a published release: no tag was cut and no GitHub release
> was created. Annulled as a release by CR-DE-003.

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