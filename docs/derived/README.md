# Derived tables

Tables derived mechanically from the source specification, and the ingest
report recording how they were produced.

These are **derived views**, not source content. Each table is generated from
the specification text by `scripts/ingest_specification.py`, and each carries
the source location it was derived from. The specification itself is the
authority; where a table and the specification disagree, the specification
wins.

They live under `docs/` because they are documentation artefacts about the
specification, not catalogue records. The catalogue itself is at `entities/`,
in the upstream layout, with `CATALOG.yaml` as its index.

## Contents

| Path | What it is |
|---|---|
| `ingest-report.yaml` | What the ingest run produced: which tables were derived, from which source sections, and what was skipped |
| `tables/` | The derived tables, one file per source table |
