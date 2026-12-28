#!/usr/bin/env python3
"""Template instantiator (MA-A-007).

Fills the charter, business case and KPI dashboard templates with values from
a values file, producing documents in which no slot is left open.

The mapping between a template's slots and the form's fields is not inferred:
it is declared in a fill map under model/fill-maps/, one per template. The
tool fails when:

  * a slot names a value key the values file does not supply;
  * a slot names a field the form does not declare and the map does not list
    under extras;
  * a form field is carried by neither a slot nor a not_carried entry with a
    reason (nothing from the form is silently dropped);
  * a slot cannot be located in the template;
  * an unfilled slot remains after filling.

Usage:
    python3 scripts/instantiate_template.py \
        --fill-map model/fill-maps/charter.fill.yaml \
        --values examples/template-instantiation/values.yaml \
        --key charter --out out.md
    Add --check to verify a committed document is current.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLACEHOLDER_RE = re.compile(r"\[[^\]\n]+\]")
EMPTY_LABEL_RE = re.compile(r"^\s*-\s+.+:\s*$")


def load(path: pathlib.Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def render_value(value) -> str:
    if isinstance(value, list):
        return ", ".join(str(v) for v in value)
    return str(value)


def heading_span(lines: list[str], heading: str | None) -> tuple[int, int]:
    if heading is None:
        return 0, len(lines)
    if heading not in lines:
        raise SystemExit(f"template does not contain the heading {heading!r}")
    start = lines.index(heading)
    end = len(lines)
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("## "):
            end = i
            break
    return start, end


def validate_map(fill_map: dict, form: dict, values: dict) -> None:
    form_fields = {f for s in form["sections"] for f in s["fields"]}
    extras = set(fill_map.get("extras") or [])
    slot_fields = {s["field"] for s in fill_map["slots"]}
    not_carried = {n["field"] for n in fill_map.get("not_carried") or []}

    for slot in fill_map["slots"]:
        field = slot["field"]
        if field not in form_fields and field not in extras:
            raise SystemExit(
                f"slot {field!r} is neither a form field nor a declared extra"
            )
        if field not in values:
            raise SystemExit(f"slot {field!r} has no value in the values file")

    uncovered = form_fields - slot_fields - not_carried
    if uncovered:
        raise SystemExit(
            f"form fields carried by nothing and not declared: {sorted(uncovered)}"
        )
    for entry in fill_map.get("not_carried") or []:
        if entry["field"] not in form_fields:
            raise SystemExit(f"not_carried entry {entry['field']!r} is not a form field")
        if not entry.get("reason"):
            raise SystemExit(f"not_carried entry {entry['field']!r} has no reason")
    for extra in extras:
        if extra not in values:
            raise SystemExit(f"extra {extra!r} has no value in the values file")


def fill(template: str, fill_map: dict, values: dict) -> str:
    lines = template.splitlines()
    for slot in fill_map["slots"]:
        value = render_value(values[slot["field"]])
        start, end = heading_span(lines, slot.get("heading"))
        if fill_map["style"] == "placeholder":
            block = "\n".join(lines[start:end])
            match = slot["match"]
            if match not in block:
                raise SystemExit(
                    f"slot {slot['field']!r}: {match!r} is not present "
                    f"in {slot.get('heading') or 'the template'}"
                )
            block = block.replace(match, value, 1)
            lines[start:end] = block.splitlines()
        elif fill_map["style"] == "label":
            label = slot["label"]
            target = re.compile(rf"^(\s*)-\s+{re.escape(label)}:?\s*$")
            hit = None
            for i in range(start, end):
                m = target.match(lines[i])
                if m:
                    hit = i
                    break
            if hit is None:
                raise SystemExit(
                    f"slot {slot['field']!r}: label {label!r} is not present "
                    f"in {slot.get('heading') or 'the template'}"
                )
            indent = target.match(lines[hit]).group(1)
            lines[hit] = f"{indent}- {label}: {value}"
        else:
            raise SystemExit(f"unknown fill style {fill_map['style']!r}")

    text = "\n".join(lines)
    if fill_map["style"] == "placeholder":
        leftover = PLACEHOLDER_RE.findall(text)
        if leftover:
            raise SystemExit(f"unfilled placeholders remain: {leftover}")
    else:
        doc_lines = text.splitlines()
        leftover = []
        for i, line in enumerate(doc_lines):
            if not EMPTY_LABEL_RE.match(line):
                continue
            indent = len(line) - len(line.lstrip())
            # A label followed by more-indented bullets is a group header, not
            # an open slot (for example "- Benefits:" in the business case).
            for j in range(i + 1, len(doc_lines)):
                if not doc_lines[j].strip():
                    continue
                deeper = len(doc_lines[j]) - len(doc_lines[j].lstrip()) > indent
                if not deeper:
                    leftover.append(line)
                break
            else:
                leftover.append(line)
        if leftover:
            raise SystemExit(f"unfilled labels remain: {leftover}")
    return text + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Template instantiator")
    ap.add_argument("--fill-map", required=True)
    ap.add_argument("--values", required=True)
    ap.add_argument("--key", required=True, help="document key inside the values file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    fill_map = load(ROOT / args.fill_map) if not pathlib.Path(args.fill_map).is_absolute() else load(pathlib.Path(args.fill_map))
    values_doc = load(pathlib.Path(args.values))
    values = values_doc.get(args.key)
    if values is None:
        raise SystemExit(f"the values file has no key {args.key!r}")

    form = load(ROOT / fill_map["form"])
    template = (ROOT / fill_map["template"]).read_text(encoding="utf-8")

    validate_map(fill_map, form, values)
    rendered = fill(template, fill_map, values)

    out_path = pathlib.Path(args.out)
    if args.check:
        if not out_path.is_file():
            print(f"FAILED: {out_path} does not exist")
            return 1
        if out_path.read_text(encoding="utf-8") != rendered:
            print(f"FAILED: {out_path} is stale; regenerate it")
            return 1
        print(f"OK: {out_path} is current ({len(fill_map['slots'])} slots filled)")
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(rendered, encoding="utf-8")
    print(f"wrote {out_path} ({len(fill_map['slots'])} slots filled)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
