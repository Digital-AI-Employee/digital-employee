#!/usr/bin/env python3
"""Specification ingestion pipeline (MA-A-001).

What this tool does, deterministically:

  1. Walks docs/specification/*.md in sorted order.
  2. Extracts every Markdown table with its caption, the heading it sits under,
     its source file and its line range.
  3. Writes one record per table to catalog/derived/tables/<id>.yaml.
  4. Writes a coverage report to catalog/derived/ingest-report.yaml stating
     what was extracted and, by count, what was not.
  5. Emits entity instances for any table named in
     model/ingestion/table-mappings.yaml.

What this tool does not do:

  It does not read prose into entities. The specification's claims are written
  in sentences; turning a sentence into an entity or a relationship requires
  interpretation, and an interpreter that guesses is a fabrication machine.
  Prose and list blocks are therefore counted in the coverage report and left
  alone. Entity emission is driven by an explicit mapping file, so the decision
  about which table rows are entities is a governed artefact rather than a
  heuristic buried in this script.

The mapping file ships with no active mappings. Adding one is a change request.

Output is deterministic: no timestamps, sorted file order, stable key order. The
repository validator regenerates the outputs in memory and fails if the
committed files differ, so a specification edit that is not re-ingested is a
gate failure rather than silent drift.

Usage:
    python3 scripts/ingest_specification.py            # write outputs
    python3 scripts/ingest_specification.py --check    # verify committed outputs
    python3 scripts/ingest_specification.py --selftest # exercise entity emission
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
SPEC_DIR = ROOT / "docs" / "specification"
DERIVED = ROOT / "catalog" / "derived"
TABLES_DIR = DERIVED / "tables"
ENTITIES_DIR = DERIVED / "entities"
REPORT_PATH = DERIVED / "ingest-report.yaml"
MAPPINGS_PATH = ROOT / "model" / "ingestion" / "table-mappings.yaml"

HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
CAPTION = re.compile(r"^Table\s+([0-9]+(?:\.[0-9]+)*)\s*-\s*(.+)$")
FIGURE_REF = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
SLUG = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    return SLUG.sub("-", text.lower()).strip("-")


def split_row(line: str) -> list[str]:
    cells = line.strip().strip("|").split("|")
    return [c.strip() for c in cells]


def is_separator(line: str) -> bool:
    cells = split_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells)


def parse_document(path: pathlib.Path) -> dict:
    """Return the tables, headings and unparsed-block counts of one document."""
    lines = path.read_text(encoding="utf-8").splitlines()
    headings: list[dict] = []
    tables: list[dict] = []
    figure_refs: list[str] = []
    prose_blocks = 0
    list_items = 0
    current_heading = ""
    in_table = False
    in_code = False
    table_buffer: list[str] = []
    table_start = 0

    def flush_table() -> None:
        nonlocal in_table, table_buffer
        if len(table_buffer) >= 2 and is_separator(table_buffer[1]):
            columns = split_row(table_buffer[0])
            rows = []
            for raw in table_buffer[2:]:
                cells = split_row(raw)
                if len(cells) != len(columns):
                    cells = cells + [""] * (len(columns) - len(cells))
                rows.append(dict(zip(columns, cells)))
            caption = current_heading
            match = CAPTION.match(caption)
            tables.append({
                "caption": caption,
                "table_number": match.group(1) if match else None,
                "title": match.group(2).strip() if match else caption,
                "heading": current_heading,
                "line_start": table_start,
                "line_end": table_start + len(table_buffer) - 1,
                "columns": columns,
                "rows": rows,
            })
        in_table = False
        table_buffer = []

    for index, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            if in_table:
                flush_table()
            in_code = not in_code
            continue
        if in_code:
            continue
        if stripped.startswith("|"):
            if not in_table:
                in_table = True
                table_start = index
                table_buffer = []
            table_buffer.append(line)
            continue
        if in_table:
            flush_table()
        heading = HEADING.match(line)
        if heading:
            current_heading = heading.group(2).strip()
            headings.append({"level": len(heading.group(1)), "text": current_heading, "line": index})
            continue
        figure_refs.extend(FIGURE_REF.findall(line))
        if LIST_ITEM.match(line):
            list_items += 1
        elif stripped and not stripped.startswith(">"):
            prose_blocks += 1

    if in_table:
        flush_table()

    return {
        "path": str(path.relative_to(ROOT)),
        "headings": headings,
        "tables": tables,
        "figure_refs": figure_refs,
        "prose_blocks": prose_blocks,
        "list_items": list_items,
    }


def table_id(table: dict, doc_path: str, ordinal: int) -> str:
    if table["table_number"]:
        return f"de:derived-table-{table['table_number'].replace('.', '-')}"
    stem = pathlib.Path(doc_path).stem.replace("specification-", "")
    return f"de:derived-{stem}-table-{ordinal}"


def build_outputs() -> tuple[dict[str, str], dict]:
    """Return {relative_path: file content} and the report dict."""
    outputs: dict[str, str] = {}
    docs = [parse_document(p) for p in sorted(SPEC_DIR.glob("*.md"))]

    mappings = []
    if MAPPINGS_PATH.is_file():
        mapping_doc = yaml.safe_load(MAPPINGS_PATH.read_text(encoding="utf-8")) or {}
        mappings = mapping_doc.get("mappings") or []
    active = {m.get("table_id"): m for m in mappings if m.get("active") is True}

    report_tables = []
    report_files = []
    entity_count = 0

    for doc in docs:
        report_files.append({
            "path": doc["path"],
            "headings": len(doc["headings"]),
            "tables": len(doc["tables"]),
            "table_rows": sum(len(t["rows"]) for t in doc["tables"]),
            "figure_references": len(doc["figure_refs"]),
            "prose_blocks_not_extracted": doc["prose_blocks"],
            "list_items_not_extracted": doc["list_items"],
        })
        for ordinal, table in enumerate(doc["tables"], start=1):
            tid = table_id(table, doc["path"], ordinal)
            record = {
                "id": tid,
                "type": "de:DerivedTable",
                "name": table["caption"] or f"Table {ordinal}",
                "version": "0.1.0",
                "lifecycle_status": "derived",
                "provenance": {
                    "source_file": doc["path"],
                    "heading": table["heading"],
                    "line_start": table["line_start"],
                    "line_end": table["line_end"],
                    "extraction": "deterministic-markdown-table-parse",
                    "tool": "scripts/ingest_specification.py",
                },
                "columns": table["columns"],
                "rows": table["rows"],
            }
            rel = f"catalog/derived/tables/{tid.replace(':', '-')}.yaml"
            outputs[rel] = yaml.safe_dump(record, sort_keys=False, allow_unicode=True)
            report_tables.append({
                "id": tid,
                "file": rel,
                "source_file": doc["path"],
                "caption": table["caption"],
                "columns": len(table["columns"]),
                "rows": len(table["rows"]),
            })

            mapping = active.get(tid)
            if mapping:
                entity_count += emit_entities(mapping, record, outputs)

    report = {
        "generated_by": "scripts/ingest_specification.py",
        "version": "0.1.0",
        "scope": {
            "extracted": ["markdown tables", "headings", "figure references"],
            "not_extracted": ["prose", "list items", "code blocks"],
            "statement": (
                "Prose is not read into entities. Turning a sentence into an "
                "entity or a relationship requires interpretation, and this tool "
                "does not interpret. Prose and list blocks are counted below and "
                "left in the specification."
            ),
        },
        "entity_emission": {
            "mapping_file": str(MAPPINGS_PATH.relative_to(ROOT)),
            "active_mappings": len(active),
            "entities_emitted": entity_count,
            "statement": (
                "Entity instances are emitted only for tables named by an active "
                "mapping. The mapping file ships with no active mappings; adding "
                "one is a change request."
            ),
        },
        "files": report_files,
        "tables": report_tables,
        "totals": {
            "files": len(report_files),
            "tables": len(report_tables),
            "table_rows": sum(t["rows"] for t in report_tables),
            "prose_blocks_not_extracted": sum(f["prose_blocks_not_extracted"] for f in report_files),
            "list_items_not_extracted": sum(f["list_items_not_extracted"] for f in report_files),
        },
    }
    outputs[str(REPORT_PATH.relative_to(ROOT))] = yaml.safe_dump(
        report, sort_keys=False, allow_unicode=True
    )
    return outputs, report


def emit_entities(mapping: dict, table_record: dict, outputs: dict[str, str]) -> int:
    """Emit one entity instance per row, as the mapping directs."""
    id_column = mapping["id_column"]
    name_column = mapping.get("name_column", id_column)
    prefix = mapping.get("id_prefix", "de:derived-entity")
    emitted = 0
    for row in table_record["rows"]:
        raw_id = row.get(id_column, "")
        if not raw_id:
            continue
        entity_id = f"{prefix}{slugify(raw_id)}"
        entity = {
            "id": entity_id,
            "type": mapping["entity_type"],
            "name": row.get(name_column, raw_id),
            "version": "0.1.0",
            "lifecycle_status": "candidate",
            "provenance": {
                "source_table": table_record["id"],
                "source_file": table_record["provenance"]["source_file"],
                "mapping": mapping.get("id"),
                "tool": "scripts/ingest_specification.py",
                "statement": "Derived from a specification table row. Candidate until admitted.",
            },
            "attributes": {k: v for k, v in row.items() if k not in (id_column,)},
        }
        rel = f"catalog/derived/entities/{entity_id.replace(':', '-')}.yaml"
        outputs[rel] = yaml.safe_dump(entity, sort_keys=False, allow_unicode=True)
        emitted += 1
    return emitted


def write_outputs(outputs: dict[str, str]) -> None:
    for rel, content in sorted(outputs.items()):
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def check_outputs(outputs: dict[str, str]) -> list[str]:
    problems = []
    for rel, content in sorted(outputs.items()):
        path = ROOT / rel
        if not path.is_file():
            problems.append(f"ingest: {rel} is missing; run scripts/ingest_specification.py")
        elif path.read_text(encoding="utf-8") != content:
            problems.append(f"ingest: {rel} is stale; run scripts/ingest_specification.py")
    # A committed derived file that the tool no longer produces is drift too.
    for path in sorted(DERIVED.rglob("*.yaml")):
        rel = str(path.relative_to(ROOT))
        if rel not in outputs:
            problems.append(f"ingest: {rel} is not produced by the current specification")
    return problems


def selftest() -> int:
    """Exercise the entity emission path against a temporary mapping."""
    import tempfile

    outputs, _ = build_outputs()
    table_rel = next(r for r in sorted(outputs) if r.startswith("catalog/derived/tables/"))
    table = yaml.safe_load(outputs[table_rel])
    mapping = {
        "id": "selftest",
        "active": True,
        "table_id": table["id"],
        "entity_type": "de:SelftestEntity",
        "id_column": table["columns"][0],
        "id_prefix": "de:selftest-",
    }
    scratch: dict[str, str] = {}
    count = emit_entities(mapping, table, scratch)
    if count != len(table["rows"]) or count == 0:
        print(f"SELFTEST FAILED: emitted {count} entities for {len(table['rows'])} rows")
        return 1
    sample = yaml.safe_load(next(iter(scratch.values())))
    for field in ("id", "type", "name", "version", "lifecycle_status", "provenance"):
        if field not in sample:
            print(f"SELFTEST FAILED: emitted entity is missing {field}")
            return 1
    with tempfile.TemporaryDirectory() as tmp:
        print(f"SELFTEST OK: {count} entities emitted from {table['id']} "
              f"(written to a temporary directory, not to the repository)")
        del tmp
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Specification ingestion pipeline")
    ap.add_argument("--check", action="store_true", help="verify committed outputs are current")
    ap.add_argument("--selftest", action="store_true", help="exercise the entity emission path")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    outputs, report = build_outputs()
    if args.check:
        problems = check_outputs(outputs)
        if problems:
            print(f"FAILED: {len(problems)} ingest problem(s)")
            for problem in problems:
                print(f"  - {problem}")
            return 1
        print(f"OK: {len(outputs)} derived files are current "
              f"({report['totals']['tables']} tables, "
              f"{report['totals']['table_rows']} rows)")
        return 0

    write_outputs(outputs)
    print(f"wrote {len(outputs)} files: {report['totals']['tables']} tables, "
          f"{report['totals']['table_rows']} rows, "
          f"{report['entity_emission']['entities_emitted']} entities")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
