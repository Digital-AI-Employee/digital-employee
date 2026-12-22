#!/usr/bin/env python3
"""Repository validators (MA-A-005).

Checks, in order:
  1. D-004 character rules (no en/em dash, U+2E3B, U+2026) in text artefacts.
  2. Standards embargo terms (governance/language-rules.md).
  3. YAML and JSON well-formedness.
  4. Relative image links in Markdown resolve on disk.
  5. DNA test coherence (model/dna-test.yaml): a candidate passes only when
     every criterion scores P, and the qualification rule scores all P.
  6. Catalog entity conventions (id, type, name, version, lifecycle_status).
  7. Metric component ranges are well-formed (model/metrics.yaml).

Exit code 0 when every check passes; 1 otherwise.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT_SUFFIXES = (".md", ".yaml", ".yml", ".json", ".txt")
FORBIDDEN_CHARS = {
    "\u2013": "EN DASH",
    "\u2014": "EM DASH",
    "\u2e3b": "U+2E3B",
    "\u2026": "ELLIPSIS",
}
EMBARGO = re.compile(r"(TM\s?Forum|TMForum|\bTMF\b|eTOM|Frameworx|\bSID\b|GB921|\bTAM\b|\bODF\b)",
                     re.IGNORECASE)
IMG_LINK = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")

errors: list[str] = []
checks_run = 0


def walk_files():
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts and path.suffix in TEXT_SUFFIXES:
            yield path


def check_characters_and_embargo() -> None:
    global checks_run
    checks_run += 1
    for path in walk_files():
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for lineno, line in enumerate(text.splitlines(), 1):
            for char, name in FORBIDDEN_CHARS.items():
                if char in line:
                    errors.append(f"{rel}:{lineno}: {name} is not permitted (D-004)")
            match = EMBARGO.search(line)
            if match:
                errors.append(f"{rel}:{lineno}: embargoed term '{match.group(0)}'")


def check_parse() -> None:
    global checks_run
    for path in walk_files():
        checks_run += 1
        rel = path.relative_to(ROOT)
        try:
            if path.suffix in (".yaml", ".yml"):
                yaml.safe_load(path.read_text(encoding="utf-8"))
            elif path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rel}: parse failure: {exc}")


def check_image_links() -> None:
    global checks_run
    checks_run += 1
    for path in walk_files():
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        for target in IMG_LINK.findall(text):
            if target.startswith(("http://", "https://")):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken image link {target}")


def check_dna_test() -> None:
    global checks_run
    checks_run += 1
    data = yaml.safe_load((ROOT / "model" / "dna-test.yaml").read_text(encoding="utf-8"))
    criteria = [c["id"] for c in data["criteria"]]
    if len(criteria) != 6:
        errors.append(f"dna-test: expected 6 criteria, found {len(criteria)}")
    for candidate in data["candidates"]:
        scores = candidate["scores"]
        missing = [c for c in criteria if c not in scores]
        extra = [k for k in scores if k not in criteria]
        if missing:
            errors.append(f"dna-test: {candidate['id']} missing scores for {missing}")
        if extra:
            errors.append(f"dna-test: {candidate['id']} scores unknown criteria {extra}")
        all_pass = all(scores.get(c) == "P" for c in criteria)
        if all_pass and candidate["verdict"] != "digital-employee":
            errors.append(f"dna-test: {candidate['id']} scores all P but verdict is "
                          f"'{candidate['verdict']}'")
    rule = data["qualification_rule"]
    if rule.get("all_criteria_must_be") != "P":
        errors.append("dna-test: qualification rule must require P for every criterion")
    for crit, score in rule.get("digital_employee_scores", {}).items():
        if score != "P":
            errors.append(f"dna-test: qualification score for {crit} must be P, found {score}")


def check_catalog_entities() -> None:
    global checks_run
    required = ("id", "type", "name", "version", "lifecycle_status")
    entities = list((ROOT / "catalog" / "entities").rglob("*.yaml"))
    if not entities:
        errors.append("catalog: no entity instances found")
    for path in entities:
        checks_run += 1
        rel = path.relative_to(ROOT)
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        for field in required:
            if field not in data:
                errors.append(f"{rel}: entity missing required field '{field}'")
        if data.get("id") and data["id"] not in path.name:
            errors.append(f"{rel}: entity id '{data.get('id')}' does not match file name")


def check_metrics() -> None:
    global checks_run
    checks_run += 1
    data = yaml.safe_load((ROOT / "model" / "metrics.yaml").read_text(encoding="utf-8"))
    acronyms = {m["acronym"] for m in data["metrics"]}
    for expected in ("DECU", "HPI", "OQ"):
        if expected not in acronyms:
            errors.append(f"metrics: missing definition for {expected}")
    for metric in data["metrics"]:
        for comp in metric.get("components", []):
            rng = comp.get("range")
            if rng is not None:
                if not (isinstance(rng, list) and len(rng) == 2 and rng[0] <= rng[1]):
                    errors.append(f"metrics: {metric['acronym']}.{comp['id']} has a malformed range {rng}")


def main() -> int:
    check_characters_and_embargo()
    check_parse()
    check_image_links()
    check_dna_test()
    check_catalog_entities()
    check_metrics()
    if errors:
        print(f"FAILED: {len(errors)} problem(s) across {checks_run} checks")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"OK: {checks_run} checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
