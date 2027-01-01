# Release policy - Digital AI Employee organisation

This policy governs when a release may be cut across the repositories of the
`Digital-AI-Employee` organisation. It is the enforcement arm of the
organisation's purpose: the organisation is the authoritative home for the
Digital Employee concept, and a release is the claim that a stated scope has
been met.

## 1. The scheme

| Form | Meaning | Tag | Compatibility claim |
|---|---|---|---|
| `0.x.y-alpha.N` | Pre-release milestone. Per-repository. | none | none |
| `0.x.y-beta.N` | Release candidate. Per-repository. | none | cross-repository conformance asserted |
| `1.0.0` | First organisation-wide release. | yes | the organisation asserts completeness |

`1.0.0` is the only version that may be tagged or published as a release. It is
not a version number in the ordinary sense; it is a claim about the state of
sixteen repositories at once.

## 2. Why the first release is withheld

A release is a promise about completeness. Publishing `0.4.1` while fourteen
sibling repositories are single-README placeholders would have asserted a
completeness that did not exist. The version headings that carried that
assertion have been annulled by `CR-DE-003` and re-labelled as pre-release
milestones.

The alternative, releasing `0.1.0` immediately and incrementing, was rejected.
It would have made the numbering the thing that is trustworthy and the
coverage the thing that is provisional. The numbering should track coverage.

## 3. The completeness gate

`1.0.0` is cut only when every one of the sixteen repositories satisfies all
seven criteria:

1. **Registry record.** A record exists in the organisation's
   `registry/repositories.yaml`.
2. **Scope stated.** The README states the repository's scope and its inbound
   and outbound references.
3. **Shared CI.** The CI runs the organisation's shared reusable validation
   workflow (`.github/workflows/reusable-validate.yml`), not a private copy.
4. **Governed.** The content is governed by a change request, and that CR is
   closed.
5. **Conformance position.** The repository declares its position against the
   canonical repository: `reference`, `specialisation` or `implementation`.
6. **Valid records.** Any records held validate against the upstream entity
   schema and carry `catalog_ref` blocks in the upstream EGV-013 form.
7. **Resolving references.** Cross-references resolve against pinned upstream
   revisions.

### Current status

All sixteen repositories satisfy all seven criteria, and the organisation's
licence posture holds. The gate reads the live organisation through the
GitHub API rather than a declared list, cross-checks that population against
the registry and the release plan in both directions, and evaluates each
repository's real content.

The gate also reports a content census, separately from the criteria. The
thirteen sibling repositories currently hold a governance shell and no
published content, and the census says so. A green completeness verdict is a
statement about conformance, not a statement about volume, and the gate
keeps the two apart.

The check remains falsifiable: it reads reality, so a repository that drifts
out of conformance is reported on the next run.

## 4. The executable gate

The gate is implemented in the organisation's `.github` repository as
`scripts/check_org_completeness.py`. It reads the live organisation through
the GitHub API, cross-checks it against `registry/repositories.yaml` and
`registry/releases.yaml` in both directions, and evaluates each repository
against the seven criteria, the organisation's licence posture, and a content
census. It prints a table and exits non-zero if any repository fails any
criterion, if the licence posture fails, or if the registry has drifted from
the live organisation.

Run it locally:

```bash
python3 scripts/check_org_completeness.py
```

The rules themselves live in `scripts/org_conformance.py`, which is the same
module every repository's CI runs through the shared reusable validation
workflow. There is one implementation of the rules, so a repository cannot
pass its own CI while failing this gate, or the reverse.

## 5. Version numbering within the gate

A repository advances `0.x.y-alpha.N` to `0.x.y-beta.N` when it satisfies
criteria 1 to 5. It advances to `1.0.0` only with the organisation, when all
sixteen satisfy all seven.

Alpha and beta carry no compatibility claim, so a consumer that wants a stable
contract has exactly one thing to wait for, and it is worth waiting for.

## 6. Relationship to the canonical repository

The canonical repository (`digital-employee`) is where the concept, the
specification, the model and the conformance harness live. It is the reference
point against which every sibling repository declares its conformance position.
It does not release independently: it releases with the organisation.
