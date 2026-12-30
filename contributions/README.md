# Upstream catalogue contributions

When a Digital Employee record needs an entity that the owning upstream
catalogue does not yet publish, this directory records the request to admit it.

## Why a contribution and not a substitution

The organisation holds roles specific to Digital Employees. Where such a role
also expresses a responsibility that recurs in the wider enterprise, the
responsibility's definition belongs to the owning catalogue, not to this
organisation. Keeping a private copy would create two authorities for one
concept: the upstream catalogue would hold the general role, and this
organisation would hold a variant of it. A consumer resolving either would get
a different answer.

So the organisation raises a contribution instead of inventing a substitute.
Naming a nearby published record in place of the one that is actually meant
would be worse than either: it would bind the record to a concept it does not
hold, and the error would be invisible because the reference would resolve.

Until the owning catalogue admits the record, a Digital Employee that embodies
the role is rooted in the nearest published canonical role, and the pending
contribution is recorded alongside so that the substitution is visible and
reversible.

## The mechanism

1. **Record the contribution** in this directory, in the shape the owning
   catalogue's method expects: the target entity, the evidence gathered and its
   rating on the owning catalogue's scale, the distinctness argument, and the
   ECF overlay hypothesis.
2. **Raise it upstream** through the owning catalogue's intake channel.
3. **Root the Digital Employee record** in the nearest published canonical role
   and name the contribution that will supersede that rooting.
4. **When the catalogue admits the record**, re-point the Digital Employee at
   the canonical id, mark the contribution `admitted`, and record the
   admission.

Step 4 is a change to a normative record and therefore requires a change
request in the canonical repository.

## Enforcement

`scripts/check_candidate_contributions.py` enforces the pairing:

- A Digital Employee record may name an upstream entity that the owning
  catalogue has not published only when a raised contribution exists for it.
- A record rooted in a published role must name the contribution that will
  supersede that rooting.
- A contribution must carry an evidence rating on the owning catalogue's
  scale, a distinctness argument, and an upstream reference.

A Digital Employee record that names an unpublished upstream entity with no
contribution behind it fails the check. That is the condition this directory
exists to prevent.

## Current contributions

| Contribution | Target | Upstream reference |
|---|---|---|
| `de:contribution-role-service-request-triage-analyst` | `roles:role-service-request-triage-analyst` | [dea-catalog-roles#50](https://github.com/technehub-labs/dea-catalog-roles/issues/50) |
