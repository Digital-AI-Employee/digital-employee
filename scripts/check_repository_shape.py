#!/usr/bin/env python3
"""Check that this repository holds the upstream catalogue shape.

The upstream OpenDEA catalogue shape, as read from
technehub-labs/dea-catalog-roles and technehub-labs/dea-metamodel:

  entities/<version>/<shard>/<id>/<id>.yaml   the record, path derived from the id
  entities/<version>/<shard>/<id>/README.md   one README per entity folder
  entities/<version>/<shard>/README.md         one README per shard folder
  CATALOG.yaml                                the index
  NOTICE                                      the house notice
  GOVERNANCE.md, EVIDENCE.md                  the method documents
  dependencies.yaml                           the upstream dependencies
  schemas/                                    the record schema
  reconciliation/                             the entity system and authorship registries

This check fails when:

  - a record is not at its derived path
  - an entity folder or shard folder has no README
  - a README does not state the record id and the derived path
  - CATALOG.yaml is missing an entity, or names one that is not on disk
  - CATALOG.yaml's counts disagree with the entities it lists
  - a required method document is absent
  - the shard letter does not follow the upstream CR-MET-024 rule

Usage:
    python3 scripts/check_repository_shape.py
    python3 scripts/check_repository_shape.py --verbose
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("PyYAML is required: pip install pyyaml\n")
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "CATALOG.yaml",
    "NOTICE",
    "GOVERNANCE.md",
    "EVIDENCE.md",
    "dependencies.yaml",
    "schemas/entity.schema.json",
    "reconciliation/entity-system-registry.yaml",
    "reconciliation/authorship-fields.yaml",
    "docs/distinctness-register.md",
    "docs/family-recurrence-register.md",
]

# The type prefix stripped before the shard letter is taken.
TYPE_PREFIXES = ("role-category-",)


def shard_of(record_id: str) -> str:
    """The upstream CR-MET-024 shard rule.

    Strip the namespace, then the type prefix, then take the first letter of
    the name part.
    """
    name = record_id.split(":", 1)[-1]
    for prefix in TYPE_PREFIXES:
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    return name[0].lower()


def derived_path(record_id: str, version: str = "v1-alpha") -> str:
    shard = shard_of(record_id)
    return f"entities/{version}/{shard}/{record_id}/{record_id}.yaml"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    problems: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            problems.append(f"{rel}: required repository-shape file is absent")

    catalog_path = ROOT / "CATALOG.yaml"
    entities: dict[str, dict] = {}
    if catalog_path.is_file():
        try:
            cat = yaml.safe_load(catalog_path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as exc:
            problems.append(f"CATALOG.yaml: parse failure: {exc}")
            cat = {}
        block = cat.get("catalog") or {}
        for field in ("abbreviation", "entity_id", "repo", "status", "counts",
                      "cross_cutting", "entities"):
            if field not in block:
                problems.append(f"CATALOG.yaml: catalog.{field} is missing")
        for entry in block.get("entities") or []:
            rid = entry.get("id")
            if not rid:
                problems.append("CATALOG.yaml: an entity entry has no id")
                continue
            entities[rid] = entry
            expected = derived_path(rid)
            actual = entry.get("path")
            if actual != expected:
                problems.append(
                    f"CATALOG.yaml: {rid} path is {actual!r}, expected the derived "
                    f"path {expected!r}"
                )
            if not (ROOT / expected).is_file():
                problems.append(f"CATALOG.yaml: {rid} names a path that is not on disk")
            for field in ("lifecycle_status", "version", "last_modified"):
                if field not in entry:
                    problems.append(f"CATALOG.yaml: {rid} entry is missing {field!r}")

        counts = block.get("counts") or {}
        if counts.get("entities") != len(entities):
            problems.append(
                f"CATALOG.yaml: counts.entities is {counts.get('entities')!r} but "
                f"{len(entities)} entities are listed"
            )
        if counts.get("canonical") != len(entities):
            problems.append(
                f"CATALOG.yaml: counts.canonical is {counts.get('canonical')!r} but "
                f"{len(entities)} entities are listed"
            )

    # Every record on disk must be in the index, and must sit at its derived
    # path with a README beside it.
    on_disk = 0
    entities_root = ROOT / "entities"
    if entities_root.is_dir():
        for record in sorted(entities_root.rglob("*.yaml")):
            on_disk += 1
            rel = record.relative_to(ROOT)
            try:
                doc = yaml.safe_load(record.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError as exc:
                problems.append(f"{rel}: parse failure: {exc}")
                continue
            rid = doc.get("id")
            if not rid:
                problems.append(f"{rel}: record has no id")
                continue
            if str(rel) != derived_path(rid):
                problems.append(
                    f"{rel}: record id {rid!r} is not at its derived path "
                    f"{derived_path(rid)!r}"
                )
            if rid not in entities:
                problems.append(f"{rel}: record {rid!r} is not listed in CATALOG.yaml")
            folder = record.parent
            readme = folder / "README.md"
            if not readme.is_file():
                problems.append(f"{folder.relative_to(ROOT)}: entity folder has no README.md")
            else:
                text = readme.read_text(encoding="utf-8")
                if f"`{rid}`" not in text:
                    problems.append(
                        f"{readme.relative_to(ROOT)}: does not state the record id {rid!r}"
                    )
                if str(rel) not in text:
                    problems.append(
                        f"{readme.relative_to(ROOT)}: does not state the derived path"
                    )
            if not (record.parent.parent / "README.md").is_file():
                problems.append(
                    f"{record.parent.parent.relative_to(ROOT)}: shard folder has no README.md"
                )

    if on_disk != len(entities):
        problems.append(
            f"{on_disk} record(s) on disk but {len(entities)} listed in CATALOG.yaml"
        )

    if args.verbose:
        for rid, entry in sorted(entities.items()):
            print(f"  {rid}: {entry.get('path')}")

    print(f"records on disk: {on_disk}")
    print(f"records in the index: {len(entities)}")

    if problems:
        print()
        for problem in problems:
            print(f"FAILED: {problem}")
        print(f"FAILED: {len(problems)} problem(s)")
        return 1
    print("OK: the repository holds the upstream catalogue shape")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
