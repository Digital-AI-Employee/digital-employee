# CR-DE-003 - Annul the unreleased releases and rebase the version scheme

**Status:** closed by implementation, 2026-12-30
**Target:** `VERSION`, `CHANGELOG.md`, `docs/release-policy.md`,
`.github/registry/releases.yaml` (organisation), `scripts/check_org_completeness.py`
(organisation)

## Issue

The repository has published three version headings in `CHANGELOG.md`:
`0.3.0` (2026-12-27), `0.4.0` (2026-12-28) and `0.4.1` (2026-12-28). None of
them was ever released. There is no tag on the repository and there is no
GitHub release:

```
gh api repos/Digital-AI-Employee/digital-employee/tags    -> no output
gh api repos/Digital-AI-Employee/digital-employee/releases -> no output
git ls-remote --tags origin                                -> no output
```

The three headings describe completed work, but they are written in the
register of published releases. A reader of `CHANGELOG.md` alone cannot tell
that no artefact was ever published for them, and a consumer that pins
`0.4.1` by reading the changelog would be pinning a version that does not
exist.

This is a governance defect of the same class as the v0.2.0 metamodel pointer,
which named `v0.3.0` and resolved to no artefact. The correction is the same:
name only what exists.

## Decision requested

1. Annul the three version headings as releases. Their content is retained
   and stays in the changelog, re-labelled as pre-release milestones.
2. Rebase the version scheme so that a published release can only be cut
   when the organisation-wide completeness gate is met.
3. Establish the completeness gate itself, as an executable check, so that
   "release when complete" is enforceable rather than aspirational.

## The rebase

The version scheme becomes:

| Form | Meaning |
|---|---|
| `0.x.y-alpha.N` | Pre-release. Per-repository. No compatibility claim. No tag. |
| `0.x.y-beta.N` | Release candidate. Per-repository. Cross-repository conformance asserted. No tag. |
| `1.0.0` | The first organisation-wide release. Cut only when the completeness gate passes for all sixteen repositories. |

`VERSION` moves from `0.4.1` to `0.5.0-alpha.0`. The three existing changelog
headings become `0.3.0-alpha.0`, `0.4.0-alpha.0` and `0.4.1-alpha.0`, each
with a date, each explicitly marked as a milestone that was never released.

The rebase is not cosmetic. It removes the possibility of a consumer reading a
version that does not exist, and it makes the first real release mean
something: `1.0.0` is the assertion that the organisation is complete, and
the gate is what makes that assertion checkable.

## The completeness gate

`1.0.0` is cut only when, for every one of the sixteen repositories:

1. It has a registry record in the organisation's `registry/repositories.yaml`.
2. Its README states its scope and its inbound and outbound references.
3. Its CI runs the organisation's shared reusable validation workflow.
4. Its content is governed by a change request, and the CR is closed.
5. It declares its conformance position against the canonical repository:
   `reference`, `specialisation` or `implementation`.
6. Any records it holds validate against the upstream entity schema and carry
   `catalog_ref` blocks in the upstream EGV-013 form.
7. Its cross-references resolve against pinned upstream revisions.

Criterion 1 currently fails for fourteen of the sixteen repositories. That is
the honest starting position, and the gate must report it as such. A gate that
passes on the day it is written is not a gate.

## Impact

Normative for the release scheme. Not normative for the concept, the model,
the specification or any catalogue record: none of those change. The content
of the three annulled milestones is retained verbatim.

## Verification

- `scripts/check_org_completeness.py` reports criterion 1 failing for
  fourteen repositories and exits non-zero against the current state.
- The check passes only when every repository satisfies every criterion.
- No tag exists for `0.3.0`, `0.4.0` or `0.4.1`, before or after this change.
- `VERSION` matches the pre-release form.

## Closure

**Implementation:** `b623653ad2f3853afb8323c8a1eb196705c71c4b`, in
`feature/org-release-rebase` (PR #53).

## Status note, added later

The text above is left as it was written, and describes the state at the time
of implementation. The gate's verdict has since moved: the organisation now
satisfies all seven criteria in all sixteen repositories. See `CR-DE-004` for
the change that did it, and `docs/release-policy.md` for the current status.


**Organisation side:** `Digital-AI-Employee/.github` at
`b3e7593f06fe66bc6b6bd06b58d969762366eeca`, which adds
`registry/releases.yaml`, `registry/upstream-catalogues.yaml` and
`scripts/check_org_completeness.py` (PR #1 in the organisation repository).

**Verification at closure:** the gate was proved able to fail and to pass. The
real current state is 0 of 15 content repositories meeting all seven criteria.
A conformant fixture passes, and six independent mutations each turn exactly
one criterion red and restore green. The gate is written against the real
state rather than against a fixture, so it reports honestly on day one.
