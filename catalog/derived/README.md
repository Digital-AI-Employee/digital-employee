# Derived Catalogue - Machine Extraction of the Specification (MA-A-001)

This directory holds what `scripts/ingest_specification.py` extracts from
`docs/specification/`. It is generated. Do not edit it by hand: run the tool,
and let `scripts/validate.py` fail the build when the committed files drift
from the specification.

## What is here

- `tables/` - one record per specification table, with the caption, the heading
  it sits under, the source file, the line range, the column names and the rows
  as key-value data.
- `ingest-report.yaml` - the coverage report: every file scanned, how many
  headings, tables, rows and figure references it carries, and how many prose
  blocks and list items were left unextracted.
- `entities/` - entity instances emitted from tables named by an active mapping
  in `model/ingestion/table-mappings.yaml`. The mapping file ships with no
  active mappings, so this directory is empty until a change request adds one.

## What is deliberately absent

Prose is not read into entities. A sentence becomes an entity or a
relationship only through interpretation, and an extractor that guesses would
manufacture catalogue content the source does not state. The report counts the
prose blocks and list items that were left in place so the gap is visible
rather than silent.

## Lifecycle

Derived records carry `lifecycle_status: derived`. Entities emitted through a
mapping carry `lifecycle_status: candidate` and are not admitted until a change
request admits them.
