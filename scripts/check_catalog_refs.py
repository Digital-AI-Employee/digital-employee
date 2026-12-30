#!/usr/bin/env python3
"""Check the EGV-013 catalog reference blocks in this repository.

EGV-013 (upstream CR-025 sec 2) requires that any reference from a governed
artefact to an entity owned by another catalogue is represented by an embedded
`catalog_ref` block with EXACTLY these five keys and no others:

    catalog          a urn:opendea:catalog:* identity, mapped through the
                     authoritative portfolio register. A GitHub repository slug
                     is NOT a catalogue identity.
    pinned_version   the declared release or immutable revision of the
                     target-owning catalogue at the reference baseline.
    entity_id        the canonical identifier of the referenced entity.
    lifecycle_status the target's authoritative lifecycle state at the pin.
    role             the governed semantic purpose, from the controlled
                     vocabulary: skill, capability, process, data,
                     information, interface, component, guardrail, model,
                     assessment.

This checker enforces the shape, the identity form, the role vocabulary and
the catalogue identity list. It does NOT assert that the target record exists
upstream: that is a resolution question, and upstream's own pin manifest
governs which catalogues have owner-confirmed immutable pins. A reference to a
catalogue without an owner-confirmed pin is reported as pending, not as
passing silently and not as a hard failure, because the block is still
well-formed and still names a real catalogue.

Usage:
    python3 scripts/check_catalog_refs.py
    python3 scripts/check_catalog_refs.py --verbose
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

CATALOG_REF_KEYS = frozenset({
    "catalog", "pinned_version", "entity_id", "lifecycle_status", "role",
})

# EGV-013 sec 2.1 controlled reference-role vocabulary.
ROLE_VOCABULARY = frozenset({
    "skill", "capability", "process", "data", "information",
    "interface", "component", "guardrail", "model", "assessment",
})

# Catalogue identities from the upstream portfolio register
# (dea-governance/registers/catalog-portfolio.yaml, register v15).
KNOWN_CATALOGUES = frozenset({
    "urn:opendea:catalog:actors",
    "urn:opendea:catalog:agent-foundry",
    "urn:opendea:catalog:business-capabilities",
    "urn:opendea:catalog:business-processes",
    "urn:opendea:catalog:concepts",
    "urn:opendea:catalog:digital-identities",
    "urn:opendea:catalog:guardrails",
    "urn:opendea:catalog:metrics",
    "urn:opendea:catalog:organizational-units",
    "urn:opendea:catalog:roles",
    "urn:opendea:catalog:skills",
    "urn:opendea:catalog:stakeholders",
})

# Lifecycle states a target may hold at a pinned baseline.
#
# The vocabulary is the UNION of what the upstream catalogues actually declare,
# not an invented list. Each catalogue carries its own entity-system registry
# with its own valid_states, and they differ:
#
#   dea-catalog-business-processes     proposed, admitted, deprecated, retired,
#                                       superseded
#   dea-catalog-business-capabilities  candidate, observed, corroborated,
#                                       normalized, ecf-mapped
#   the metamodel lifecycle vocabulary  proposed, planned, scaffold, active,
#                                       deprecated, retired
#
# `candidate` was found in use by dea-catalog-business-capabilities and by
# dea-catalog-business-processes records, so a checker that omitted it would
# have rejected a legitimate upstream state.
LIFECYCLE_STATES = frozenset({
    # metamodel lifecycle vocabulary
    "proposed", "planned", "scaffold", "active", "deprecated", "retired",
    # business-processes registry
    "admitted", "superseded",
    # business-capabilities registry
    "candidate", "observed", "corroborated", "normalized", "ecf-mapped",
    # dea-catalog-actors catalogue-level state
    "draft",
})

# The upstream pin manifest (dea-governance/registers/catalog-reference-pins.yaml)
# records owner-confirmed immutable pins for these catalogues. A reference to
# any other catalogue is well-formed but awaits upstream owner confirmation.
OWNER_CONFIRMED = frozenset({
    "urn:opendea:catalog:application-components",
    "urn:opendea:catalog:system-functions",
    "urn:opendea:catalog:information-system-services",
    "urn:opendea:catalog:integration-interfaces",
    "urn:opendea:catalog:concepts",
    "urn:opendea:catalog:business-capabilities",
    "urn:opendea:catalog:business-objects",
    "urn:opendea:catalog:metrics",
    "urn:opendea:catalog:controls",
})

SCAN_ROOTS = ("model", "examples", "catalog")
SKIP_DIRS = {".git", ".github", "__pycache__", "site", "build", "dist"}


def walk_catalog_refs(node, path="$"):
    """Yield (jsonpath, block) for every catalog_ref mapping in a document."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "catalog_ref":
                yield path, value
            yield from walk_catalog_refs(value, f"{path}.{key}")
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from walk_catalog_refs(value, f"{path}[{index}]")


def iter_documents():
    for root_name in SCAN_ROOTS:
        root = ROOT / root_name
        if not root.is_dir():
            continue
        for path in sorted(root.rglob("*.yaml")):
            if any(part in SKIP_DIRS for part in path.parts):
                continue
            try:
                doc = yaml.safe_load(path.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                yield path, None, f"parse failure: {exc}"
                continue
            if isinstance(doc, dict):
                yield path, doc, None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    seen = 0
    pending: set[str] = set()

    for path, doc, failure in iter_documents():
        rel = path.relative_to(ROOT)
        if failure:
            errors.append(f"{rel}: {failure}")
            continue
        for jsonpath, block in walk_catalog_refs(doc):
            seen += 1
            where = f"{rel}{jsonpath}"
            if not isinstance(block, dict):
                errors.append(f"{where}: catalog_ref is not a mapping")
                continue
            missing = CATALOG_REF_KEYS - set(block)
            extra = set(block) - CATALOG_REF_KEYS
            if missing:
                errors.append(f"{where}: catalog_ref is missing {sorted(missing)}")
            if extra:
                errors.append(f"{where}: catalog_ref has extra keys {sorted(extra)}")
            if missing:
                continue
            catalog = block["catalog"]
            if not isinstance(catalog, str) or not catalog.startswith("urn:opendea:catalog:"):
                errors.append(
                    f"{where}: catalog {catalog!r} is not a urn:opendea:catalog:* identity"
                )
                continue
            if catalog not in KNOWN_CATALOGUES:
                errors.append(f"{where}: catalogue {catalog!r} is not in the portfolio register")
            elif catalog not in OWNER_CONFIRMED:
                pending.add(catalog)
            if not str(block["entity_id"]).strip():
                errors.append(f"{where}: entity_id is empty")
            if block["role"] not in ROLE_VOCABULARY:
                errors.append(
                    f"{where}: role {block['role']!r} is not in the EGV-013 "
                    "controlled vocabulary"
                )
            if block["lifecycle_status"] not in LIFECYCLE_STATES:
                errors.append(
                    f"{where}: lifecycle_status {block['lifecycle_status']!r} is "
                    "not a recognised lifecycle state"
                )
            if not str(block["pinned_version"]).strip():
                errors.append(f"{where}: pinned_version is empty")

    print(f"catalog_ref blocks checked: {seen}")
    if pending:
        print()
        print("references to catalogues awaiting an upstream owner-confirmed pin:")
        for catalog in sorted(pending):
            print(f"  {catalog}")
        print(
            "  These blocks are well-formed and name real catalogues. They are not"
        )
        print(
            "  owner-confirmed upstream, so their resolution is pending rather than"
        )
        print(
            "  asserted. Recorded in docs/traceability/opendea-conformance.yaml."
        )
    if errors:
        print()
        for error in errors:
            print(f"FAILED: {error}")
        print(f"FAILED: {len(errors)} problem(s) in {seen} catalog_ref block(s)")
        return 1
    print("OK: every catalog_ref block conforms to EGV-013")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())