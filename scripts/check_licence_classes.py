#!/usr/bin/env python3
"""Check that every tracked path is classified into exactly one licence class.

The repository carries two licences, one per artefact class. The classification
is the manifest at docs/licence-classes.yaml. This check fails when:

  - a tracked path is in no class
  - a path is in two classes
  - a classified path does not exist
  - a class names a licence file that is absent
  - a class names a licence file whose content does not match the licence it
    claims
  - a class's licence is not one the organisation uses

The point of the check is that a split licence rots silently. A new script is
added and inherits whatever the root LICENSE happens to say, and nothing
notices until a consumer asks which terms apply to it.

Usage:
    python3 scripts/check_licence_classes.py
    python3 scripts/check_licence_classes.py --verbose
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("PyYAML is required: pip install pyyaml\n")
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "licence-classes.yaml"

# The licences the organisation uses, and the marker each licence file
# contains. Checking the marker catches a licence file replaced with the wrong
# text, which the path classification alone would not.
KNOWN_LICENCES = {
    "Apache-2.0": {
        "file": "LICENSE",
        "marker": "Apache License",
        "also": "Version 2.0, January 2004",
    },
    "MIT": {
        "file": "scripts/LICENSE",
        "marker": "MIT License",
        "also": "Permission is hereby granted, free of charge",
    },
}

# Files that carry no licence-bearing content and are classified as neither.
# Listed in the manifest; the check confirms the two agree.
EXPECTED_UNCLASSIFIED = {
    "LICENSE", "NOTICE", "scripts/LICENSE", "docs/licensing.md",
    "docs/licence-classes.yaml",
}


def tracked_files() -> list[str]:
    proc = subprocess.run(
        ["git", "ls-files"], capture_output=True, text=True, cwd=ROOT
    )
    if proc.returncode != 0:
        sys.stderr.write("git ls-files failed; the licence class check needs git\n")
        raise SystemExit(2)
    return [line for line in proc.stdout.splitlines() if line.strip()]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    problems: list[str] = []

    if not MANIFEST.is_file():
        print(f"FAILED: {MANIFEST.relative_to(ROOT)} is missing")
        return 1
    doc = yaml.safe_load(MANIFEST.read_text(encoding="utf-8")) or {}

    classes = doc.get("classes") or {}
    if not classes:
        print("FAILED: the licence class manifest declares no classes")
        return 1

    # 1. Each class names a known licence, and its licence file is present and
    #    carries the right text.
    for name, spec in classes.items():
        licence = spec.get("licence")
        if licence not in KNOWN_LICENCES:
            problems.append(f"class {name!r} names licence {licence!r}, which the organisation does not use")
            continue
        expected = KNOWN_LICENCES[licence]
        declared_file = spec.get("licence_file")
        if declared_file != expected["file"]:
            problems.append(
                f"class {name!r} declares licence_file {declared_file!r} but "
                f"licence {licence} lives in {expected['file']!r}"
            )
            continue
        path = ROOT / expected["file"]
        if not path.is_file():
            problems.append(f"class {name!r}: licence file {expected['file']!r} is absent")
            continue
        text = path.read_text(encoding="utf-8")
        if expected["marker"] not in text or expected["also"] not in text:
            problems.append(
                f"class {name!r}: {expected['file']!r} does not contain the "
                f"{licence} text"
            )

    # 1b. A directory-scoped licence must actually scope the class it governs.
    #     Upstream's mechanism is a subtree carrying its own LICENSE, as in
    #     technehub-labs/dea-metamodel/assessment-models. A licence in a
    #     subdirectory governs that subtree. If a class claims paths outside
    #     the licence file's directory, the licence does not reach them.
    for name, spec in classes.items():
        licence = spec.get("licence")
        if licence not in KNOWN_LICENCES:
            continue
        licence_path = ROOT / KNOWN_LICENCES[licence]["file"]
        scope = licence_path.parent
        if scope == ROOT:
            continue
        prefix = str(scope.relative_to(ROOT)) + "/"
        for path in spec.get("paths") or []:
            if not path.startswith(prefix):
                problems.append(
                    f"class {name!r}: {path!r} lies outside the subtree that "
                    f"{licence_path.name} governs ({prefix!r}); the licence "
                    "does not reach it"
                )

    # 2. Build the claimed-path map and look for overlaps.
    claimed: dict[str, list[str]] = {}
    for name, spec in classes.items():
        for path in spec.get("paths") or []:
            claimed.setdefault(path, []).append(name)

    for path, owners in sorted(claimed.items()):
        if len(owners) > 1:
            problems.append(f"{path}: claimed by more than one class: {', '.join(sorted(owners))}")
        if not (ROOT / path).exists():
            problems.append(f"{path}: classified but not present in the tree")

    # 3. Every tracked path must be claimed exactly once, except the
    #    explicitly unclassified ones.
    unclassified = set(doc.get("unclassified") or [])
    if unclassified != EXPECTED_UNCLASSIFIED:
        problems.append(
            "the manifest's unclassified list does not match the expected set: "
            f"expected {sorted(EXPECTED_UNCLASSIFIED)}, manifest has {sorted(unclassified)}"
        )

    tracked = set(tracked_files())
    for path in sorted(tracked):
        if path in unclassified:
            continue
        if path not in claimed:
            problems.append(
                f"{path}: tracked but in no licence class. Add it to "
                "docs/licence-classes.yaml"
            )

    # 4. A class may not claim a path that is not tracked.
    for path in sorted(claimed):
        if path not in tracked and (ROOT / path).exists():
            problems.append(
                f"{path}: classified but not tracked by git; it would not be "
                "distributed under the licence it claims"
            )

    if args.verbose:
        for name, spec in sorted(classes.items()):
            print(f"  class {name}: {spec.get('licence')} ({len(spec.get('paths') or [])} paths)")

    print(f"tracked files: {len(tracked)}")
    print(f"classified paths: {len(claimed)}")
    for name, spec in sorted(classes.items()):
        print(f"  {name}: {spec.get('licence')} - {len(spec.get('paths') or [])} paths")
    print(f"unclassified: {len(unclassified)}")

    if problems:
        print()
        for problem in problems:
            print(f"FAILED: {problem}")
        print(f"FAILED: {len(problems)} problem(s)")
        return 1
    print("OK: every tracked path is classified into exactly one licence class")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())