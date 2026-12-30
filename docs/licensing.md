# Licensing

This repository is licensed under two licences, one per artefact class. The
split is by artefact class rather than by organisation, and it follows the
upstream OpenDEA convention.

## The two classes

| Class | Licence | File | Covers |
|---|---|---|---|
| Content | Apache-2.0 | `LICENSE` | Specification, documentation, research, catalogue and model records, examples, data, JSON Schema |
| Software | MIT | `scripts/LICENSE` | Validation scripts, the conformance probe, the reference checkers, and the tooling under `scripts/` |

A `NOTICE` file at the repository root records the organisation, the year and
the licence, in the same form every upstream content repository uses.

## Why the split exists

**Upstream splits it.** Every upstream content repository is Apache-2.0 and
carries a NOTICE file: `dea-metamodel`, `dea-catalog-roles`,
`dea-catalog-skills`, `dea-catalog-actors`,
`dea-catalog-business-capabilities`, `dea-catalog-concepts`,
`dea-catalog-metrics`, and `dea-architecture-framework`. The upstream
governance tooling repository, `dea-governance`, is MIT and carries no NOTICE,
consistent with MIT being the licence used for tooling rather than for
published content.

**The mechanism is directory-scoped.** Upstream does not split a repository by
writing a manifest of classes. It writes a licence into the subtree that
carries the other kind of artefact. `technehub-labs/dea-metamodel` is
Apache-2.0 at its root and holds an MIT `LICENSE` inside
`assessment-models/`, which is the subtree carrying that project's software.
This repository uses the same mechanism: `scripts/LICENSE` is MIT inside an
Apache-2.0 repository.

**A content licence applied to software is the wrong instrument.** The
repository previously carried Creative Commons Attribution 4.0 International
uniformly, over specification text, YAML model records, Python scripts and
GitHub Actions workflows alike. CC-BY-4.0 is a licence for content. Applied to
executable tooling it carries attribution and share-alike obligations that
software licences do not, and it omits the express patent grant and the
modification grant that a consumer of a validator, a workflow or a schema
reasonably expects. Apache-2.0 grants the patent licence and states the
modification terms; it is also what every upstream content repository uses,
so a consumer of this organisation's artefacts and a consumer of upstream's
are then under the same terms.

**The organisation's artefacts are consumed by machines as much as read by
people.** A YAML model record consumed by a validator is data. Apache-2.0 is
the licence upstream applies to that class of artefact.

## What is not covered

The source document is not redistributed by this repository. No licence term
here covers it. `docs/traceability/source-fidelity.yaml` maps the source's
normative content to this repository's distillation, so a reader holding the
source can check the fidelity of the distillation without this repository
distributing the source.

## Enforcement

`docs/licence-classes.yaml` classifies every tracked path into exactly one
class. `scripts/check_licence_classes.py` checks that classification, and
fails when:

- a tracked path is in no class
- a path is claimed by two classes
- a classified path does not exist in the tree
- a class names a licence file that is absent
- a licence file does not carry the text of the licence it claims
- a class claims paths outside the subtree its directory-scoped licence governs

The check runs as a gate inside `scripts/validate.py`.

The point of the check is that a split licence rots silently. A new script is
added, it inherits whatever the root licence happens to say, and nothing
notices until a consumer asks which terms apply to it. The classification is
exhaustive rather than exemplary for that reason: a path that is not listed is
a failure, not an oversight.

## Changing the classification

Edit `docs/licence-classes.yaml`, listing the path under the class that
governs it. If the class changes, the licence file at the path named by
`licence_file` must change with it, and the checker verifies the text.
