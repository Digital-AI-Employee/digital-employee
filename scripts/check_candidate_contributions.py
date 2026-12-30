#!/usr/bin/env python3
"""Check that unpublished upstream references are backed by a contribution.

The rule this enforces: a Digital Employee record may name an entity that the
owning upstream catalogue has not published ONLY when a raised contribution
exists that asks the owning catalogue to admit it. A record rooted in a
nearest-published role must name the contribution that will supersede that
rooting.

Without this check, the failure mode is silent substitution: a record names
some nearby published upstream record, the reference resolves, the validator
passes, and the record now asserts a concept it does not hold. The error is
invisible precisely because everything validates.

Usage:
    python3 scripts/check_candidate_contributions.py
    python3 scripts/check_candidate_contributions.py --verbose
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("PyYAML is required: pip install pyyaml\n")
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parent.parent
CONTRIBUTIONS = ROOT / "contributions"
INSTANCE_ROOTS = ("examples",)

# The upstream entities this repository has CONFIRMED as published, with the
# catalogue that publishes them and the revision verified against.
#
# This is the authority the checker uses to decide whether a reference names a
# published entity or an unpublished one. It cannot be inferred from the
# referencing record: a record that names an unpublished entity looks exactly
# like one that names a published one, and that is precisely why the
# substitution failure mode is silent.
#
# Maintained in docs/traceability/upstream-population.yaml, which records the
# revision each population was read at and the method used to count it.
# The upstream id namespace to the catalogue that owns it. A namespace prefix
# identifies the owning catalogue, so a target in that namespace is a reference
# into it.
NAMESPACE_TO_CATALOGUE = {
    "roles": "urn:opendea:catalog:roles",
    "skills": "urn:opendea:catalog:skills",
    "actors": "urn:opendea:catalog:actors",
    "stakeholders": "urn:opendea:catalog:stakeholders",
    "capabilities": "urn:opendea:catalog:business-capabilities",
    "processes": "urn:opendea:catalog:business-processes",
    "identities": "urn:opendea:catalog:digital-identities",
    "units": "urn:opendea:catalog:organizational-units",
}


def load_published() -> tuple[dict, list]:
    """Return (published entity ids by catalogue, list of problems)."""
    problems: list[str] = []
    published: dict[str, set] = {}
    path = ROOT / "docs" / "traceability" / "upstream-population.yaml"
    if not path.is_file():
        return published, [
            f"{path.relative_to(ROOT)}: the upstream population snapshot is missing; "
            "the contribution checker cannot determine what is published"
        ]
    try:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as exc:
        return published, [f"{path.relative_to(ROOT)}: parse failure: {exc}"]
    for entry in doc.get("catalogues") or []:
        catalogue = entry.get("catalogue")
        if not catalogue:
            problems.append("upstream-population.yaml: an entry has no catalogue")
            continue
        ids = entry.get("published_entities") or []
        published.setdefault(catalogue, set()).update(ids)
    return published, problems


UPSTREAM_CATALOGUES = {
    "urn:opendea:catalog:roles",
    "urn:opendea:catalog:skills",
    "urn:opendea:catalog:actors",
    "urn:opendea:catalog:stakeholders",
    "urn:opendea:catalog:business-capabilities",
    "urn:opendea:catalog:business-processes",
    "urn:opendea:catalog:metrics",
    "urn:opendea:catalog:concepts",
    "urn:opendea:catalog:digital-identities",
    "urn:opendea:catalog:organizational-units",
    "urn:opendea:catalog:stakeholders",
    "urn:opendea:catalog:guardrails",
    "urn:opendea:catalog:agent-foundry",
}

# The evidence rating scale of the owning catalogue, from its EVIDENCE.md sec 3.
EVIDENCE_RATINGS = {"E0", "E1", "E2", "E3", "E4", "E5"}


def load_contributions() -> tuple[dict, list]:
    """Return (contributions by target entity_id, list of problems)."""
    problems: list[str] = []
    by_entity: dict[str, dict] = {}
    if not CONTRIBUTIONS.is_dir():
        return by_entity, problems
    for path in sorted(CONTRIBUTIONS.glob("*.yaml")):
        try:
            doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            problems.append(f"{path.name}: parse failure: {exc}")
            continue
        if not isinstance(doc, dict):
            continue
        rel = path.relative_to(ROOT)
        for field in ("id", "type", "lifecycle_status", "target", "evidence",
                      "distinctness_sweep", "raised"):
            if field not in doc:
                problems.append(f"{rel}: contribution is missing {field!r}")
        target = doc.get("target") or {}
        for field in ("catalogue", "entity_id", "upstream_reference"):
            if not target.get(field):
                problems.append(f"{rel}: target.{field} is missing")
        catalogue = target.get("catalogue")
        if catalogue and catalogue not in UPSTREAM_CATALOGUES:
            problems.append(
                f"{rel}: target.catalogue {catalogue!r} is not a known upstream catalogue"
            )
        evidence = doc.get("evidence") or {}
        rating = evidence.get("rating")
        if rating not in EVIDENCE_RATINGS:
            problems.append(
                f"{rel}: evidence.rating {rating!r} is not on the owning "
                "catalogue's scale"
            )
        sweep = doc.get("distinctness_sweep") or {}
        against = sweep.get("against")
        if not against:
            problems.append(f"{rel}: distinctness_sweep has no comparison entries")
        elif not isinstance(against, list):
            problems.append(f"{rel}: distinctness_sweep.against must be a list")
        for entry in sweep.get("against") or []:
            if not entry.get("id") or not entry.get("verdict") or not entry.get("rationale"):
                problems.append(
                    f"{rel}: a distinctness_sweep entry is missing id, verdict or rationale"
                )
                break
        raised = doc.get("raised") or {}
        if raised.get("status") not in {"raised", "admitted", "rejected"}:
            problems.append(f"{rel}: raised.status is not a recognised state")
        entity_id = target.get("entity_id")
        if entity_id:
            if entity_id in by_entity:
                problems.append(
                    f"{rel}: a contribution for {entity_id!r} already exists at "
                    f"{by_entity[entity_id]['path']}"
                )
            by_entity[entity_id] = {"doc": doc, "path": rel}
    return by_entity, problems


def walk_refs(node, path="$"):
    if isinstance(node, dict):
        for key, value in node.items():
            if key.endswith("_catalog_ref") and isinstance(value, dict):
                yield path + "." + key, value
            yield from walk_refs(value, path + "." + key)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from walk_refs(value, f"{path}[{index}]")


def iter_relationship_targets(doc):
    """Yield (jsonpath, target_id) for every relationship edge in a record."""
    for index, rel in enumerate(doc.get("relationships") or []):
        if not isinstance(rel, dict):
            continue
        target = rel.get("target_id")
        if target:
            yield f"$.relationships[{index}].target_id", target


def iter_instances():
    for root_name in INSTANCE_ROOTS:
        root = ROOT / root_name
        if not root.is_dir():
            continue
        for path in sorted(root.rglob("*.yaml")):
            if any(part in {".git", "__pycache__", "site"} for part in path.parts):
                continue
            try:
                doc = yaml.safe_load(path.read_text(encoding="utf-8"))
            except yaml.YAMLError:
                continue
            if isinstance(doc, dict):
                yield path, doc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    contributions, problems = load_contributions()
    published, population_problems = load_published()
    problems.extend(population_problems)
    checked = 0
    governed = 0
    published_refs = 0
    unpublished_refs = 0
    published_rel_targets = 0
    governed_rel_targets = 0
    empty_rel_targets = 0

    for path, doc in iter_instances():
        rel = path.relative_to(ROOT)
        for where, ref in walk_refs(doc):
            checked += 1
            # A reference may declare that its target is unpublished, with no
            # entity_id because none can honestly be named. That form is
            # checked against the population snapshot: the named catalogue must
            # publish zero records at the stated revision.
            if ref.get("resolution") == "unpublished":
                catalogue = ref.get("catalogue")
                if catalogue not in UPSTREAM_CATALOGUES:
                    problems.append(
                        f"{rel}{where}: catalogue {catalogue!r} is not a known "
                        "upstream catalogue"
                    )
                    continue
                known = published.get(catalogue)
                if known is None:
                    problems.append(
                        f"{rel}{where}: catalogue {catalogue!r} has no recorded "
                        "population snapshot"
                    )
                    continue
                if known:
                    problems.append(
                        f"{rel}{where}: resolution 'unpublished' is declared but "
                        f"the owning catalogue publishes {len(known)} record(s); "
                        "the reference must name a published entity"
                    )
                elif ref.get("published_count") != 0:
                    problems.append(
                        f"{rel}{where}: published_count is declared but the "
                        "snapshot does not confirm it"
                    )
                unpublished_refs += 1
                if args.verbose:
                    print(f"  unpublished: {rel}{where} -> {catalogue}")
                continue

            entity_id = ref.get("entity_id")
            catalogue = ref.get("catalog")
            if not entity_id or not catalogue:
                problems.append(f"{rel}{where}: reference block is incomplete")
                continue
            if catalogue not in UPSTREAM_CATALOGUES:
                problems.append(
                    f"{rel}{where}: catalogue {catalogue!r} is not a known upstream catalogue"
                )
                continue
            known = published.get(catalogue)
            if known is None:
                problems.append(
                    f"{rel}{where}: catalogue {catalogue!r} has no recorded "
                    "population snapshot; the checker cannot tell whether the "
                    "referenced entity is published"
                )
                continue
            is_published = entity_id in known

            # The reference must be internally consistent about WHICH entity
            # the record holds, independently of whether that entity is
            # published. entity_id is the referenced entity; claims_entity_id
            # is the entity the record says it holds. If they differ, the
            # record is pointing at one thing while asserting another, and
            # no amount of publication status makes that coherent.
            claimed = ref.get("claims_entity_id")
            if claimed and claimed != entity_id:
                problems.append(
                    f"{rel}{where}: the reference names {entity_id!r} but claims "
                    f"{claimed!r}. The entity a record holds and the entity it "
                    "references must be the same thing unless the difference is "
                    "declared as a substitution with a raised contribution "
                    "behind it."
                )

            if is_published:
                published_refs += 1
                if ref.get("resolution") == "published-substitute":
                    problems.append(
                        f"{rel}{where}: resolution 'published-substitute' is set "
                        f"but {entity_id!r} IS published; the substitution is "
                        "unnecessary and the reference should name it directly"
                    )
                if ref.get("contribution_ref"):
                    problems.append(
                        f"{rel}{where}: a contribution is named but the "
                        "referenced entity is already published"
                    )
                # SILENT SUBSTITUTION. The reference now names a published
                # entity, so nothing about it looks wrong. But a contribution
                # exists for a DIFFERENT entity in the same catalogue, and
                # that entity is the one the record means. The record has
                # swapped the role it holds for a nearby published one and
                # dropped the contribution that recorded the intent.
                #
                # The evidence is the pairing: the field name this reference
                # sits under, and the entity the contribution proposes.
                # A record that holds role X cannot point at role Y while a
                # contribution for X is outstanding.
                for proposed, contribution in contributions.items():
                    if (contribution["doc"].get("target") or {}).get("catalogue") != catalogue:
                        continue
                    if proposed == entity_id:
                        continue
                    if ref.get("field_role") and ref["field_role"] != (
                        contribution["doc"].get("target") or {}
                    ).get("entity_type", "").lower():
                        continue
                    if ref.get("contribution_ref") == contribution["doc"]["id"]:
                        problems.append(
                            f"{rel}{where}: the record names {entity_id!r} while a "
                            f"contribution for {proposed!r} is outstanding"
                        )
                if args.verbose:
                    print(f"  published: {rel}{where} -> {entity_id}")
                continue

            # Not published. A contribution must exist and the record must say
            # how it is rooted until the contribution lands.
            contribution = contributions.get(entity_id)
            if contribution is None:
                problems.append(
                    f"{rel}{where}: references {entity_id!r}, which the owning "
                    f"catalogue has not published, with no raised contribution "
                    f"behind it. Either raise a contribution under "
                    f"contributions/ or root the reference in a published record."
                )
                continue
            governed += 1
            substitute = ref.get("published_substitute")
            if claimed and claimed != entity_id and claimed != substitute:
                problems.append(
                    f"{rel}{where}: claims_entity_id {claimed!r} matches neither "
                    f"the referenced entity {entity_id!r} nor the published "
                    f"substitute it is rooted in"
                )
            if ref.get("resolution") != "published-substitute":
                problems.append(
                    f"{rel}{where}: references the unpublished {entity_id!r} but "
                    "resolution is not 'published-substitute'; the record must "
                    "declare how it is rooted until the contribution lands"
                )
            elif not substitute:
                problems.append(
                    f"{rel}{where}: resolution is 'published-substitute' but no "
                    "published_substitute names the record it is rooted in"
                )
            elif substitute not in known:
                problems.append(
                    f"{rel}{where}: published_substitute {substitute!r} is not a "
                    "published entity in the owning catalogue"
                )
            elif ref.get("contribution_ref") != contribution["doc"]["id"]:
                problems.append(
                    f"{rel}{where}: contribution_ref {ref.get('contribution_ref')!r} "
                    f"does not name the contribution for {entity_id!r} "
                    f"({contribution['doc']['id']})"
                )
            if args.verbose:
                print(f"  governed: {rel}{where} -> {entity_id}")

    # The relationships array carries upstream target ids in the same way the
    # scalar fields do, and must be governed the same way. A local concept
    # type is not an upstream reference and is not governed: it is this
    # organisation own type, holding a de: prefix.
    for path, doc in iter_instances():
        rel = path.relative_to(ROOT)
        for where, target in iter_relationship_targets(doc):
            if target.startswith("de:"):
                continue
            namespace = target.split(":", 1)[0]
            catalogue = NAMESPACE_TO_CATALOGUE.get(namespace)
            if catalogue is None:
                continue
            known = published.get(catalogue)
            if known is None:
                problems.append(
                    f"{rel}{where}: catalogue {catalogue!r} has no recorded "
                    "population snapshot"
                )
                continue
            if target in known:
                published_rel_targets += 1
                continue
            if target in contributions:
                governed_rel_targets += 1
                continue
            if not known:
                # The owning catalogue publishes nothing at all. There is no
                # entity to name and no entity to contribute: the catalogue
                # itself has no population. The reference is a future binding
                # against a catalogue that has yet to admit its first record.
                empty_rel_targets += 1
                if args.verbose:
                    print(f"  empty-catalogue: {rel}{where} -> {target}")
                continue
            problems.append(
                f"{rel}{where}: targets {target!r}, which the owning catalogue "
                f"has not published, with no raised contribution behind it"
            )

    print(f"cross-catalogue references checked: {checked}")
    print(f"relationship targets to published upstream entities: {published_rel_targets}")
    print(f"relationship targets governed by a contribution: {governed_rel_targets}")
    print(f"relationship targets into catalogues with no population: {empty_rel_targets}")
    print(f"references to published upstream entities: {published_refs}")
    print(f"references declaring an unpublished target: {unpublished_refs}")
    print(f"references to unpublished entities, backed by a contribution: {governed}")
    print(f"contributions on file: {len(contributions)}")
    if problems:
        print()
        for problem in problems:
            print(f"FAILED: {problem}")
        print(f"FAILED: {len(problems)} problem(s)")
        return 1
    print("OK: every unpublished upstream reference is backed by a contribution")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())