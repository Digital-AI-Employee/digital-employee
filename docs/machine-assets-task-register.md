# Machine Assets Task Register - Digital Employee Concept Repository

This register identifies the tasks that lead from the normative text of the
specification to machine assets: artefacts that software can parse, validate,
or execute. It is the bridge between the concept as written and the concept as
an operable discipline.

Two classes are tracked:

- **Normative machine assets (MA-N)**: machine-readable statements of the rules
  of the concept itself. They let a tool check whether a Digital Employee
  instance, a charter, or a relationship claim conforms.
- **Automation machine assets (MA-A)**: executable assets that operate the
  discipline: pipelines, calculators, generators, validators.

Every task carries an identifier, its source in the specification, the asset it
produces, and a status. Status values: `identified`, `specified`, `built`,
`verified`.

## Normative tasks (MA-N)

| ID | Task | Source (spec) | Machine asset | Status |
|---|---|---|---|---|
| MA-N-001 | Digital Employee instance schema | S4.1.1 (hallmarks), Appendix B | `model/schemas/digital-employee.schema.json` | verified |
| MA-N-002 | Charter form schema | Appendix B | `model/forms/charter.form.yaml` | verified |
| MA-N-003 | Business case form schema | Appendix C, S8.3 | `model/forms/business-case.form.yaml` | verified |
| MA-N-004 | KPI dashboard form schema | Appendix D | `model/forms/kpi-dashboard.form.yaml` | verified |
| MA-N-005 | DNA test as decision table | S4.1.3 (Table 2.1) | `model/dna-test.yaml`: six criteria, eight candidate concepts, all-P qualification rule | verified |
| MA-N-006 | Metamodel conformance mapping | S4.1, model extension | `docs/traceability/opendea-conformance.yaml`: resolved bindings, paths and upstream findings, checked by `scripts/probe_conformance.py` | verified |
| MA-N-007 | Relationship integrity rules | S4.2, model relationships | `scripts/probe_conformance.py`: every relationship resolves to a canonical upstream id and is admissible in its own direction | verified |
| MA-N-008 | Role taxonomy conformance | Appendix A | The six role categories held as a local concept type with unverified upstream role mappings; see `docs/decisions/ADR-DE-003.md`. Gate: exactly six categories, each `classification: local-concept-type` and `upstream_role_mapping: unverified` | verified |
| MA-N-009 | DECU/HPI/OQ metric definitions | S8.2.2 (Tables 6.0, 6.1) | `model/metrics.yaml`: formulae, components, ranges, OQ dimensions, KPI groups as data | verified |
| MA-N-010 | Autonomy and supervision rule set | S4.6, S6.1.1, S6.1.3, S6.2.2, S6.2.3 | `model/policies/autonomy-supervision.yaml`: three autonomy tiers bound to the model's `de:autonomyTier` enum, per-action-class tier assignment with the cells the source leaves open marked unresolved rather than invented, authority boundary classes with graduation, the four escalation triggers, oversight patterns, feedback loops, and instance obligations attributed to fields that exist; checked by `scripts/validate.py` | verified |
| MA-N-011 | Legal liability mapping | S9.1 (Fig 6.0) | `model/liability-matrix.yaml`: the three parties and three liability types of section 9.1, six failure modes each resolved to one party with its source statement, Figure 6.0 as a flow with one primary and two conditional edges, a not-legal-advice disclaimer, and an explicit record of what the source does not settle; checked by `scripts/validate.py` | verified |
| MA-N-012 | Language rules linter config | governance/ | D-004 and embargo checks, runnable locally and in CI | verified |
| MA-N-013 | Figure provenance manifest | Appendix A figures | `assets/figures/manifest.yaml`: figure number, caption, source page, extraction method, render resolution and verification method for all twelve figures | verified |
| MA-N-014 | Source fidelity traceability | All sections | `docs/traceability/source-fidelity.yaml`: every specification section mapped to its source location and load-bearing items | verified |
| MA-N-015 | Architecture decision records | Whole model | `docs/decisions/ADR-DE-001.md` to `ADR-DE-005.md`: placement, pin, role taxonomy, Definition wording, source rights | verified |

## Automation tasks (MA-A)

| ID | Task | Source (spec) | Machine asset | Status |
|---|---|---|---|---|
| MA-A-001 | Specification ingestion pipeline | All sections | `scripts/ingest_specification.py`: deterministic extraction of every specification table into `catalog/derived/tables/` with caption, heading, source file and line range, plus a coverage report that counts the prose and list blocks deliberately left unextracted. Entity emission runs through `model/ingestion/table-mappings.yaml`, which ships with no active mappings. `scripts/validate.py` fails when the committed derived files drift from the specification | verified |
| MA-A-002 | DECU and HPI calculator | S8.2.2 | `scripts/decu.py`: DECU and HPI computed from component ranges read from `model/metrics.yaml`; warns on out-of-range inputs | verified |
| MA-A-003 | Hybrid requisition generator | S8.4 (Fig 5.1) | `scripts/generate_requisition.py` with `model/forms/hybrid-requisition.form.yaml` and `model/stakeholder-map.yaml`: emits a requisition instance from a role and task list, aggregating task capabilities by assignee, enforcing the section 8.4 baselines in the source's own wording, and attaching the Figure 5.1 stakeholder map. The worked example `examples/hybrid-team/requisition.yaml` is drift-checked by `scripts/validate.py` | verified |
| MA-A-004 | KPI dashboard generator | Appendix D | `scripts/generate_kpi_dashboard.py`: emits a dashboard definition from a Digital Employee instance, pairing the form's field ids with the appendix's metric names by reading the appendix and failing when the counts disagree, binding a metric only where the repository defines it (DECU, instance oversight) and emitting the rest with `binding: null` rather than an invented definition. The worked example `examples/hybrid-team/kpi-dashboard.definition.yaml` is drift-checked by `scripts/validate.py` | verified |
| MA-A-005 | Repository validators (CI) | governance/, schemas | `scripts/validate.py` plus `.github/workflows/validate.yml`: D-004, embargo, YAML/JSON parse, image links, DNA test coherence, catalog conventions, metric ranges, example conformance, figure manifest coverage, traceability coverage, pin agreement | verified |
| MA-A-006 | Documentation pipeline | All sections | `scripts/build_docs.py`: zero-dependency build of a static site into `site/` (gitignored build artefact) publishing README, the specification, the register, the model as data pages, and the catalog with derived tables rendered as HTML tables; links to repository files outside the published set point back to GitHub; `scripts/validate.py` rebuilds the site and fails when any local link does not resolve | verified |
| MA-A-007 | Template instantiator | templates/ | `scripts/instantiate_template.py` with `model/fill-maps/`: fills the charter, business case and KPI dashboard templates from a values file. The slot-to-field mapping is declared per template, not inferred; the tool fails when a slot has no value, when a form field is carried by neither a slot nor a stated reason, or when an unfilled slot remains. The worked example `examples/template-instantiation/` is drift-checked by `scripts/validate.py` | verified |
| MA-A-008 | Business case modeller | S8.3 (Tables 6.4, 6.5) | `scripts/model_business_case.py`: computes the human and digital cost lines, the DECU capacity by the formula in `model/metrics.yaml` with each factor checked against the range that file publishes, three-year totals and NPVs, payback, and the CapEx to OpEx composition of each side. Tables 6.4 and 6.5 are carried as source reference; inputs outside the Table 6.5 ranges produce out_of_range checks rather than invented compliance. The worked example `examples/business-case-model/` is drift-checked by `scripts/validate.py` | verified |
| MA-A-009 | Conformance probe | Model extension | `scripts/probe_conformance.py`: entity resolution, relationship admissibility and direction, specialisation chain, path admissibility, run against the pinned upstream release in CI | verified |
| MA-A-010 | Worked example instance | Model, forms | `examples/hybrid-team/`: an instance with charter, business case and KPI dashboard that validates against the JSON Schema | verified |

## Verification notes

- MA-A-002: `python3 scripts/decu.py --demo` and an explicit complex-case
  invocation both ran to exit code 0; out-of-range inputs emit a warning to
  stderr rather than failing silently.
- MA-N-010: the policy is checked against the model enum, the source's four
  escalation triggers, and the fields named by every instance obligation.
  A negative test (an escalation trigger renamed, an obligation pointed at a
  charter field that does not exist) produced `FAILED: 2 problem(s)` and exit
  code 1, so the gate is not false-green.
- MA-N-011: the matrix is checked for the three source parties, declared actors
  and liability types on every failure mode, a condition on every conditional
  mode, personal liability claimed only for the manager, the edge structure of
  Figure 6.0, and the disclaimer. A negative test (personal liability claimed
  for the AI provider, a conditional mode with its condition removed, a primary
  edge recorded as dashed) produced `FAILED: 3 problem(s)` and exit code 1.
- MA-A-001: prose ingestion is out of scope by design. A sentence becomes an
  entity only through interpretation, so the pipeline extracts tables and
  counts the prose it does not read (408 prose blocks, 149 list items). The
  emission path is exercised by `--selftest`, which wrote 6 candidate entities
  to a temporary directory. Two negative tests were run: a hand-edited derived
  table produced `FAILED: 1 problem(s)`, and an orphan derived file produced
  `FAILED: 10 problem(s)`. Both exited 1.
- MA-A-003: the generator refuses to emit when a section 8.4 baseline is
  missing (verified by removing `individual contribution measures`, exit 1).
  Two gate-level negative tests were run: a stale committed requisition
  produced `FAILED: 1 problem(s)`, and an input change without regeneration
  produced `FAILED: 1 problem(s)`. The example-schemata check was scoped to
  `type: DigitalEmployee` instances so the requisition artefacts are checked
  by the requisition gate, not by the DE instance schema.
- MA-A-004: the generator pairs 24 metrics across the five Appendix D groups
  with the form's fields and fails when the counts disagree. A stale committed
  definition produced `FAILED: 1 problem(s)` and exit 1.
- MA-A-006: `--check` builds into a temporary directory and verifies that every
  published page is present and every local href and src resolves inside the
  site. A broken figure reference failed the gate twice (broken image link in
  the source, unresolvable link in the built page) and exited 1.
- MA-A-007: the charter template wrapped one placeholder across a line
  break; the wrap was removed (content unchanged) so the placeholder is
  fillable. Two negative tests were run: a stale committed charter produced
  `FAILED: 1 problem(s)`, and a fill map missing one not_carried entry
  produced `FAILED: 1 problem(s)` naming the uncovered field. Both exited 1.
- MA-A-008: the tool consumes the MA-A-001 derived tables for its source
  reference, so the ingestion gate and the modeller gate chain. Two negative
  tests were run: a DECU factor outside the range published by
  `model/metrics.yaml` exited 1 naming the range, and a stale committed model
  produced `FAILED: 1 problem(s)` and exit 1.
- Verification tranche (2026-12-28): the eight seeded assets were verified by
  executing a negative test against each and observing the gate fire:
  MA-N-001 (an instance missing `name` failed the schema gate),
  MA-N-002 and MA-N-003 (an unmapped form field failed the instantiation gate
  naming the uncovered field), MA-N-004 (a dropped KPI field failed three
  gates: appendix pairing, form/metrics group agreement, fill map coverage),
  MA-N-005 (a candidate missing a criterion score failed the DNA gate),
  MA-N-008 (a category claiming an upstream mapping failed the role-taxonomy
  gate, which was added in this tranche as check 20),
  MA-N-009 (a malformed DECU range failed the metrics gate and the business
  case tool), MA-N-012 (an en dash in a specification file failed the D-004
  gate). Every failure exited 1 and every restoration returned the tree to
  green. With this tranche all 25 register tasks read `verified`.
- MA-A-005: `python3 scripts/validate.py` reports `OK: 258 checks passed` on the
  clean tree. A negative test (an em dash, an embargoed term, and a broken image
  link in a scratch file) produced `FAILED: 3 problem(s)` and exit code 1, so
  the validators are not false-green.

## Operating rule

When a task in this register is executed, its product is committed to this
repository and the status column is updated in the same change. The register is
the queue; the board or thread that drives the work references task IDs, not
prose summaries.
