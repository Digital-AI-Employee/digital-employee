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
  8. Every example instance validates against the JSON Schema.
  9. The figure manifest covers every published figure, and every figure in
     the manifest exists on disk.
 10. The traceability records exist and name every specification section.
 11. The metamodel pointer names a released tag and a resolvable path.
 12. The autonomy policy (model/policies/autonomy-supervision.yaml) agrees with
     the model's autonomy tier enum, covers the four escalation triggers the
     source names, and attributes every instance obligation to a field that
     exists in the artefact it names.
 13. The liability matrix (model/liability-matrix.yaml) names the three parties
     of section 9.1, resolves every failure mode to a declared actor and
     liability type, keeps conditional and personal entries consistent with the
     source, and reproduces the edge structure of Figure 6.0.
 14. The derived catalogue (docs/derived) is current against the
     specification, and every derived table record is well formed and traces to
     a source file that exists.
 15. The worked hybrid requisition is current against its input and satisfies
     the requisition form, including the section 8.4 baselines.
 16. The worked KPI dashboard definition is current against the instance, the
     form and metrics.yaml agree on the five groups, and every binding names an
     artefact that exists.
 17. The documentation pipeline builds the static site with every local link
     resolving inside it.
 18. The instantiated template documents are current against their values, and
     every fill map carries every form field, by a slot or by a stated reason.
 19. The worked business case model is current against its input and carries
     the section 8.3 range checks.
 20. The role taxonomy holds exactly the six Appendix A role categories, each
     as a local concept type with the upstream mapping marked unverified.

Exit code 0 when every check passes; 1 otherwise.
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
from pathlib import Path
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
    """Entity records hold the envelope the entity-system registry declares."""
    global checks_run
    required = ("id", "type", "name", "version", "lifecycle_status")
    entities = list((ROOT / "entities").rglob("*.yaml"))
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
        metadata = data.get("metadata") or {}
        for field in ("catalog", "metamodel_version", "entity_path"):
            if field not in metadata:
                errors.append(f"{rel}: metadata missing '{field}'")
        if metadata.get("entity_path") and metadata["entity_path"] != str(rel):
            errors.append(
                f"{rel}: metadata.entity_path is {metadata['entity_path']!r}, "
                f"expected {str(rel)!r}"
            )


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


def check_examples() -> None:
    """Every example instance validates against the JSON Schema."""
    global checks_run
    schema_path = ROOT / "model" / "schemas" / "digital-employee.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    examples = list((ROOT / "examples").rglob("*.yaml")) if (ROOT / "examples").is_dir() else []
    # Only Digital Employee instances are checked against the DE schema. Other
    # artefacts under examples/ (requisitions, generator inputs) carry their own
    # type and are checked elsewhere.
    instances = [p for p in examples
                 if (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("type")
                 in ("DigitalEmployee", "de:DigitalEmployee")]
    if not instances:
        errors.append("examples: no Digital Employee instance found")
    for path in instances:
        checks_run += 1
        rel = path.relative_to(ROOT)
        instance = yaml.safe_load(path.read_text(encoding="utf-8"))
        try:
            import jsonschema
        except ImportError:
            errors.append(f"{rel}: jsonschema is required to validate example instances")
            return
        try:
            jsonschema.validate(instance, schema)
        except jsonschema.ValidationError as exc:
            errors.append(f"{rel}: instance does not conform to the schema: {exc.message}")


def check_figure_manifest() -> None:
    """The figure manifest covers every published figure, and every entry exists."""
    global checks_run
    manifest_path = ROOT / "assets" / "figures" / "manifest.yaml"
    if not manifest_path.is_file():
        errors.append("figures: assets/figures/manifest.yaml is missing")
        return
    checks_run += 1
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    entries = manifest.get("figures") or []
    if not entries:
        errors.append("figures: manifest lists no figures")
        return
    listed = set()
    for entry in entries:
        rel = entry.get("file")
        if not rel:
            errors.append("figures: manifest entry has no file")
            continue
        listed.add(Path(rel).name)
        if not (ROOT / rel).is_file():
            errors.append(f"figures: manifest names a missing file {rel}")
        for field in ("figure", "caption", "source_page", "extraction", "verification"):
            if entry.get(field) in (None, ""):
                errors.append(f"figures: manifest entry {rel} is missing {field}")
    published = {p.name for p in (ROOT / "assets" / "figures").glob("*.png")}
    for name in sorted(published - listed):
        errors.append(f"figures: {name} is published but not listed in the manifest")


def check_traceability() -> None:
    """The traceability records exist and name every specification section."""
    global checks_run
    fidelity_path = ROOT / "docs" / "traceability" / "source-fidelity.yaml"
    conformance_path = ROOT / "docs" / "traceability" / "opendea-conformance.yaml"
    for path in (fidelity_path, conformance_path):
        checks_run += 1
        if not path.is_file():
            errors.append(f"traceability: {path.relative_to(ROOT)} is missing")
            return
    fidelity = yaml.safe_load(fidelity_path.read_text(encoding="utf-8"))
    sections = fidelity.get("sections") or []
    if not sections:
        errors.append("traceability: source-fidelity.yaml lists no sections")
    spec_dir = ROOT / "docs" / "specification"
    if spec_dir.is_dir():
        for path in sorted(spec_dir.glob("*.md")):
            checks_run += 1
            if not any(s.get("repository", "").endswith(path.name) for s in sections):
                errors.append(
                    f"traceability: specification file {path.name} is not mapped "
                    f"in source-fidelity.yaml"
                )
    conformance = yaml.safe_load(conformance_path.read_text(encoding="utf-8"))
    pin = conformance.get("upstream_pin") or {}
    for field in ("repository", "tag", "commit", "path", "sha256"):
        if not pin.get(field):
            errors.append(f"traceability: conformance record is missing pin field {field}")


def check_metamodel_pointer() -> None:
    """The allocation projection states the upstream position; the pin states
    the verified revision. They are separate files and must not be conflated."""
    global checks_run
    pointer_path = ROOT / "metamodel-pointer.yaml"
    if not pointer_path.is_file():
        errors.append("pointer: metamodel-pointer.yaml is missing")
        return
    checks_run += 1
    pointer = yaml.safe_load(pointer_path.read_text(encoding="utf-8"))

    # The allocation projection must carry the upstream allocation fields.
    metamodel = pointer.get("metamodel") or {}
    for field in ("entity_id", "class_alias", "layer", "building_block"):
        if not metamodel.get(field):
            errors.append(f"pointer: metamodel.{field} is missing")
    if metamodel.get("entity_id") and not metamodel["entity_id"].startswith("dea:"):
        errors.append(
            f"pointer: metamodel.entity_id {metamodel['entity_id']!r} is not an "
            "upstream dea: identifier"
        )
    if metamodel.get("actor_type") and metamodel["actor_type"] != "ai-agent":
        errors.append(
            f"pointer: metamodel.actor_type is {metamodel['actor_type']!r}; the "
            "Digital Employee specialises the ai-agent actor type"
        )

    # The content pin carries the verified revision.
    pin_path = ROOT / "upstream-pin.yaml"
    if not pin_path.is_file():
        errors.append("pointer: upstream-pin.yaml is missing")
        return
    checks_run += 1
    pin = yaml.safe_load(pin_path.read_text(encoding="utf-8"))
    upstream = pin.get("upstream") or {}
    for field in ("repository", "tag", "commit", "path", "sha256"):
        if not upstream.get(field):
            errors.append(f"pointer: upstream.{field} is missing")
    tag = str(upstream.get("tag") or "")
    if tag and not tag.startswith("v"):
        errors.append(f"pointer: upstream.tag {tag!r} does not name a released tag")
    compatibility = pin.get("compatibility") or {}
    if not compatibility.get("metamodel_version"):
        errors.append("pointer: compatibility.metamodel_version is missing")
    # The pointer and the conformance record must agree on the pin. A pointer
    # that names a different release than the record that was verified against
    # would let the repository claim conformance it never established.
    conformance_path = ROOT / "docs" / "traceability" / "opendea-conformance.yaml"
    if conformance_path.is_file():
        conformance = yaml.safe_load(conformance_path.read_text(encoding="utf-8"))
        record = conformance.get("upstream_pin") or {}
        for field in ("tag", "commit", "path", "sha256"):
            pointer_value = upstream.get(field)
            record_value = record.get(field)
            if pointer_value and record_value and pointer_value != record_value:
                errors.append(
                    f"pointer: upstream.{field} is {pointer_value!r} but the "
                    f"conformance record was verified against {record_value!r}"
                )


def check_autonomy_policy() -> None:
    """The autonomy policy agrees with the model and covers the source triggers."""
    global checks_run
    path = ROOT / "model" / "policies" / "autonomy-supervision.yaml"
    if not path.is_file():
        errors.append("policy: model/policies/autonomy-supervision.yaml is missing")
        return
    checks_run += 1
    policy = yaml.safe_load(path.read_text(encoding="utf-8"))
    model = yaml.safe_load((ROOT / "model" / "digital-employee.yaml").read_text(encoding="utf-8"))

    model_tiers = None
    for entity in model.get("entities", []):
        for prop in entity.get("properties", []):
            if prop.get("id") == "de:autonomyTier":
                model_tiers = prop.get("values")
    tiers = policy.get("autonomy_tiers") or []
    tier_ids = [t.get("id") for t in tiers]
    if model_tiers is None:
        errors.append("policy: the model declares no de:autonomyTier property")
    elif sorted(tier_ids) != sorted(model_tiers):
        errors.append(
            f"policy: tier ids {sorted(tier_ids)} do not match the model enum {sorted(model_tiers)}"
        )

    patterns = {p.get("id") for p in policy.get("oversight_patterns") or []}
    for tier in tiers:
        tid = tier.get("id")
        for field in ("id", "name", "provenance", "applies_when", "agent_action",
                      "approval_gate", "oversight_pattern", "required_controls"):
            if not tier.get(field):
                errors.append(f"policy: tier {tid} is missing {field}")
        if tier.get("provenance") not in ("source", "repository-extension"):
            errors.append(f"policy: tier {tid} has an unknown provenance {tier.get('provenance')!r}")
        if tier.get("oversight_pattern") not in patterns:
            errors.append(
                f"policy: tier {tid} names oversight pattern {tier.get('oversight_pattern')!r} "
                f"which is not declared"
            )

    assignment = policy.get("tier_assignment") or {}
    risk_levels = set(assignment.get("risk_levels") or [])
    reversibility = set(assignment.get("reversibility_values") or [])
    if assignment.get("unit") != "action-class":
        errors.append("policy: tier_assignment.unit must be action-class")
    for cell in assignment.get("settled_cells") or []:
        checks_run += 1
        if cell.get("tier") not in tier_ids:
            errors.append(f"policy: settled cell names unknown tier {cell.get('tier')!r}")
        for key, allowed in (("risk_level", risk_levels), ("reversibility", reversibility)):
            values = cell.get(key)
            values = values if isinstance(values, list) else [values]
            for value in values:
                if value not in allowed:
                    errors.append(f"policy: settled cell {key} value {value!r} is not declared")
    for cell in assignment.get("unresolved_cells") or []:
        checks_run += 1
        if cell.get("tier"):
            errors.append("policy: an unresolved cell must not name a tier")
        for key, allowed in (("risk_level", risk_levels), ("reversibility", reversibility)):
            values = cell.get(key)
            values = values if isinstance(values, list) else [values]
            for value in values:
                if value not in allowed:
                    errors.append(f"policy: unresolved cell {key} value {value!r} is not declared")

    required_triggers = {
        "authority-boundary-exceedance",
        "confidence-threshold",
        "anomaly-detection",
        "human-request",
    }
    triggers = (policy.get("escalation") or {}).get("triggers") or []
    present = {t.get("id") for t in triggers}
    missing = sorted(required_triggers - present)
    if missing:
        errors.append(f"policy: escalation triggers missing from the source set: {missing}")
    for trigger in triggers:
        for field in ("id", "name", "provenance", "condition", "required_action"):
            if not trigger.get(field):
                errors.append(f"policy: escalation trigger {trigger.get('id')} is missing {field}")

    # Every instance obligation must name a field that exists where it says.
    schema = json.loads((ROOT / "model" / "schemas" / "digital-employee.schema.json")
                        .read_text(encoding="utf-8"))
    instance_fields = set((schema.get("properties") or {}).keys())
    charter = yaml.safe_load((ROOT / "model" / "forms" / "charter.form.yaml")
                             .read_text(encoding="utf-8"))
    charter_fields = {f for section in charter.get("sections") or [] for f in section.get("fields") or []}
    obligations = (policy.get("instance_obligations") or {}).get("obligations") or []
    if not obligations:
        errors.append("policy: no instance obligations are declared")
    for obligation in obligations:
        checks_run += 1
        where = obligation.get("satisfied_by")
        field = obligation.get("field")
        if where == "instance_field":
            if field not in instance_fields:
                errors.append(f"policy: obligation {obligation.get('id')} names instance field "
                              f"{field!r} which the schema does not declare")
        elif where == "charter_field":
            if field not in charter_fields:
                errors.append(f"policy: obligation {obligation.get('id')} names charter field "
                              f"{field!r} which the charter form does not declare")
        else:
            errors.append(f"policy: obligation {obligation.get('id')} has unknown satisfied_by {where!r}")


def check_liability_matrix() -> None:
    """The liability matrix matches section 9.1 and Figure 6.0."""
    global checks_run
    path = ROOT / "model" / "liability-matrix.yaml"
    if not path.is_file():
        errors.append("liability: model/liability-matrix.yaml is missing")
        return
    checks_run += 1
    data = yaml.safe_load(path.read_text(encoding="utf-8"))

    disclaimer = data.get("disclaimer") or {}
    if disclaimer.get("not_legal_advice") is not True or not disclaimer.get("statement"):
        errors.append("liability: the matrix must carry a not-legal-advice disclaimer")

    figure = (data.get("source") or {}).get("figure")
    if not figure or not (ROOT / figure).is_file():
        errors.append(f"liability: source.figure {figure!r} does not resolve on disk")

    actors = data.get("actors") or []
    actor_ids = {a.get("id") for a in actors}
    required_actors = {"deploying-organization", "ai-provider", "human-supervisor"}
    missing_actors = sorted(required_actors - actor_ids)
    if missing_actors:
        errors.append(f"liability: the parties of section 9.1 are missing: {missing_actors}")
    for actor in actors:
        for field in ("id", "name", "source_label", "provenance", "source_statement"):
            if not actor.get(field):
                errors.append(f"liability: actor {actor.get('id')} is missing {field}")

    types = data.get("liability_types") or []
    type_ids = {t.get("id") for t in types}
    if not type_ids:
        errors.append("liability: no liability types are declared")
    for entry in types:
        for field in ("id", "name", "provenance", "statement"):
            if not entry.get(field):
                errors.append(f"liability: type {entry.get('id')} is missing {field}")

    flow = data.get("flow") or {}
    trigger = flow.get("trigger") or {}
    trigger_id = trigger.get("id")
    if not trigger_id or not trigger.get("name"):
        errors.append("liability: the flow has no trigger")
    edges = flow.get("edges") or []
    if not edges:
        errors.append("liability: the flow has no edges")
    known = actor_ids | {trigger_id}
    trigger_edges = [e for e in edges if e.get("from") == trigger_id]
    if len(trigger_edges) != 1 or trigger_edges[0].get("kind") != "primary":
        errors.append("liability: Figure 6.0 has exactly one primary edge out of the trigger")
    for edge in edges:
        checks_run += 1
        for end in ("from", "to"):
            if edge.get(end) not in known:
                errors.append(f"liability: flow edge {end} {edge.get(end)!r} is not a declared node")
        style = edge.get("figure_style")
        if edge.get("kind") == "primary" and style != "solid":
            errors.append("liability: a primary edge must record figure_style solid")
        if edge.get("kind") == "conditional" and style != "dashed":
            errors.append("liability: a conditional edge must record figure_style dashed")
        if edge.get("kind") not in ("primary", "conditional"):
            errors.append(f"liability: edge kind {edge.get('kind')!r} is not primary or conditional")

    modes = data.get("failure_modes") or []
    if not modes:
        errors.append("liability: no failure modes are declared")
    seen: set[str] = set()
    for mode in modes:
        checks_run += 1
        mid = mode.get("id")
        if mid in seen:
            errors.append(f"liability: duplicate failure mode id {mid}")
        seen.add(mid)
        for field in ("id", "name", "description", "liable_actor", "liability_type",
                      "provenance", "source_statement"):
            if mode.get(field) in (None, ""):
                errors.append(f"liability: failure mode {mid} is missing {field}")
        if mode.get("liable_actor") not in actor_ids:
            errors.append(f"liability: failure mode {mid} names undeclared actor "
                          f"{mode.get('liable_actor')!r}")
        if mode.get("liability_type") not in type_ids:
            errors.append(f"liability: failure mode {mid} names undeclared liability type "
                          f"{mode.get('liability_type')!r}")
        for flag in ("conditional", "personal"):
            if not isinstance(mode.get(flag), bool):
                errors.append(f"liability: failure mode {mid} must state {flag} as a boolean")
        if mode.get("conditional") is True and not mode.get("condition"):
            errors.append(f"liability: conditional failure mode {mid} states no condition")
        # The source makes personal responsibility a matter for the manager.
        if mode.get("personal") is True and mode.get("liable_actor") != "human-supervisor":
            errors.append(f"liability: failure mode {mid} claims personal liability for "
                          f"{mode.get('liable_actor')!r}, which the source does not")

    unsettled = data.get("not_settled") or []
    if not unsettled:
        errors.append("liability: the matrix must record what the source does not settle")
    for entry in unsettled:
        checks_run += 1
        for field in ("id", "statement", "status"):
            if not entry.get(field):
                errors.append(f"liability: not_settled entry {entry.get('id')} is missing {field}")
        if entry.get("status") != "not-settled-by-source":
            errors.append(f"liability: not_settled entry {entry.get('id')} has status "
                          f"{entry.get('status')!r}")


def check_ingestion() -> None:
    """The derived catalogue is current against the specification and well formed."""
    global checks_run
    tool = ROOT / "scripts" / "ingest_specification.py"
    if not tool.is_file():
        errors.append("ingest: scripts/ingest_specification.py is missing")
        return
    checks_run += 1
    result = subprocess.run(
        [sys.executable, str(tool), "--check"],
        capture_output=True, text=True, cwd=str(ROOT),
    )
    if result.returncode != 0:
        for line in (result.stdout + result.stderr).splitlines():
            line = line.strip().lstrip("- ").strip()
            if line.startswith("ingest: "):
                line = line[len("ingest: "):]
            if line and not line.startswith("FAILED:"):
                errors.append(f"ingest: {line}")

    tables_dir = ROOT / "docs" / "derived" / "tables"
    if not tables_dir.is_dir():
        errors.append("ingest: docs/derived/tables is missing")
        return
    for path in sorted(tables_dir.glob("*.yaml")):
        checks_run += 1
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        for field in ("id", "type", "name", "version", "lifecycle_status",
                      "provenance", "columns", "rows"):
            if field not in data:
                errors.append(f"ingest: {path.name} is missing {field}")
        if data.get("id") and data["id"].replace(":", "-") not in path.stem:
            errors.append(f"ingest: {path.name} does not carry its id in the filename")
        source_file = (data.get("provenance") or {}).get("source_file")
        if not source_file or not (ROOT / source_file).is_file():
            errors.append(f"ingest: {path.name} names a source file that does not exist")
        columns = data.get("columns") or []
        rows = data.get("rows") or []
        if not columns or not rows:
            errors.append(f"ingest: {path.name} has no columns or no rows")
        for row in rows:
            if set(row) != set(columns):
                errors.append(f"ingest: {path.name} has a row whose keys differ from its columns")
                break

    report_path = ROOT / "docs" / "derived" / "ingest-report.yaml"
    if not report_path.is_file():
        errors.append("ingest: docs/derived/ingest-report.yaml is missing")
        return
    checks_run += 1
    report = yaml.safe_load(report_path.read_text(encoding="utf-8"))
    tables = report.get("tables") or []
    on_disk = {str(p.relative_to(ROOT)) for p in tables_dir.glob("*.yaml")}
    reported = {t.get("file") for t in tables}
    if on_disk != reported:
        errors.append("ingest: the report and the derived tables disagree on which files exist")
    totals = report.get("totals") or {}
    if totals.get("tables") != len(tables):
        errors.append("ingest: the report total for tables disagrees with its table list")
    if totals.get("table_rows") != sum(t.get("rows", 0) for t in tables):
        errors.append("ingest: the report total for rows disagrees with its table list")
    emission = report.get("entity_emission") or {}
    if "active_mappings" not in emission or "entities_emitted" not in emission:
        errors.append("ingest: the report does not state the entity emission position")


def check_requisition() -> None:
    """The worked hybrid requisition is current and satisfies its form."""
    global checks_run
    tool = ROOT / "scripts" / "generate_requisition.py"
    input_path = ROOT / "examples" / "hybrid-team" / "requisition-input.yaml"
    output_path = ROOT / "examples" / "hybrid-team" / "requisition.yaml"
    for path in (tool, input_path, output_path):
        if not path.is_file():
            errors.append(f"requisition: {path.relative_to(ROOT)} is missing")
            return
    checks_run += 1
    result = subprocess.run(
        [sys.executable, str(tool), "--input", str(input_path), "--out", str(output_path), "--check"],
        capture_output=True, text=True, cwd=str(ROOT),
    )
    if result.returncode != 0:
        for line in (result.stdout + result.stderr).splitlines():
            line = line.strip()
            if line and not line.startswith(("OK:", "warning:")):
                errors.append(f"requisition: {line}")

    form = yaml.safe_load((ROOT / "model" / "forms" / "hybrid-requisition.form.yaml")
                          .read_text(encoding="utf-8"))
    data = yaml.safe_load(output_path.read_text(encoding="utf-8"))
    if data.get("type") != "de:HybridRequisition":
        errors.append("requisition: the instance does not declare type de:HybridRequisition")
    baselines = form["required_baselines"]
    for field in ("human_capabilities_required", "agent_capabilities_required"):
        values = {str(v).strip().lower() for v in data.get(field) or []}
        for baseline in baselines[field]:
            if baseline.strip().lower() not in values:
                errors.append(f"requisition: {field} omits the source baseline {baseline!r}")
    metric_names = {str(m.get("metric", "")).strip().lower()
                    for m in data.get("joint_performance_metrics") or []}
    for baseline in baselines["joint_performance_metrics"]:
        if baseline.strip().lower() not in metric_names:
            errors.append(f"requisition: joint_performance_metrics omits {baseline!r}")
    for component in form["required_components"]["collaboration_architecture"]:
        if not data.get(component):
            errors.append(f"requisition: collaboration component {component} is empty")
    tasks = data.get("tasks") or []
    if not tasks:
        errors.append("requisition: no tasks are declared")
    for task in tasks:
        checks_run += 1
        for field in ("id", "description", "assignee", "capabilities_required"):
            if not task.get(field):
                errors.append(f"requisition: task {task.get('id')} is missing {field}")
        if task.get("assignee") not in ("human", "agent", "joint"):
            errors.append(f"requisition: task {task.get('id')} has assignee "
                          f"{task.get('assignee')!r}")
    figure = (data.get("stakeholder_map") or {}).get("source_figure")
    if not figure or not (ROOT / figure).is_file():
        errors.append("requisition: the stakeholder map does not resolve to Figure 5.1 on disk")


def check_kpi_dashboard() -> None:
    """The worked KPI dashboard definition is current and internally bound."""
    global checks_run
    tool = ROOT / "scripts" / "generate_kpi_dashboard.py"
    instance = ROOT / "examples" / "hybrid-team" / "digital-employee.yaml"
    output = ROOT / "examples" / "hybrid-team" / "kpi-dashboard.definition.yaml"
    for path in (tool, instance, output):
        if not path.is_file():
            errors.append(f"kpi: {path.relative_to(ROOT)} is missing")
            return
    checks_run += 1
    result = subprocess.run(
        [sys.executable, str(tool), "--instance", str(instance), "--out", str(output), "--check"],
        capture_output=True, text=True, cwd=str(ROOT),
    )
    if result.returncode != 0:
        for line in (result.stdout + result.stderr).splitlines():
            line = line.strip()
            if line and not line.startswith("OK:"):
                errors.append(f"kpi: {line}")

    # The form and metrics.yaml must declare the same five groups.
    form = yaml.safe_load((ROOT / "model" / "forms" / "kpi-dashboard.form.yaml")
                          .read_text(encoding="utf-8"))
    metrics_doc = yaml.safe_load((ROOT / "model" / "metrics.yaml")
                                 .read_text(encoding="utf-8"))
    form_groups = {s["id"].replace("-", "_"): set(s["fields"]) for s in form["sections"]}
    metric_groups = {}
    for entry in metrics_doc.get("kpi_dashboard", {}).get("groups", []):
        for name, fields in entry.items():
            metric_groups[name] = set(fields)
    checks_run += 1
    if form_groups != metric_groups:
        errors.append("kpi: the form and metrics.yaml disagree on the dashboard groups")

    data = yaml.safe_load(output.read_text(encoding="utf-8"))
    if data.get("type") != "de:KpiDashboardDefinition":
        errors.append("kpi: the definition does not declare type de:KpiDashboardDefinition")
    seen: set[str] = set()
    for group in data.get("groups") or []:
        for metric in group.get("metrics") or []:
            checks_run += 1
            mid = metric.get("id")
            if mid in seen:
                errors.append(f"kpi: duplicate metric id {mid}")
            seen.add(mid)
            for field in ("id", "name", "provenance"):
                if not metric.get(field):
                    errors.append(f"kpi: metric {mid} is missing {field}")
            binding = metric.get("binding")
            if binding:
                ref = binding.get("definition_ref")
                if ref and not (ROOT / ref).is_file():
                    errors.append(f"kpi: metric {mid} binds to {ref!r} which does not exist")
                if ref and binding.get("metric_id") not in {
                    m.get("id") for m in metrics_doc.get("metrics", [])
                }:
                    errors.append(f"kpi: metric {mid} names metric_id "
                                  f"{binding.get('metric_id')!r} which metrics.yaml does not declare")
                field = binding.get("instance_field")
                if field:
                    schema = json.loads((ROOT / "model" / "schemas" / "digital-employee.schema.json")
                                        .read_text(encoding="utf-8"))
                    if field not in (schema.get("properties") or {}):
                        errors.append(f"kpi: metric {mid} binds to instance field "
                                      f"{field!r} which the schema does not declare")
    if not data.get("measurement_note"):
        errors.append("kpi: the definition must state that it carries no values")


def check_docs_pipeline() -> None:
    """The documentation pipeline builds the site with resolvable links."""
    global checks_run
    tool = ROOT / "scripts" / "build_docs.py"
    if not tool.is_file():
        errors.append("docs: scripts/build_docs.py is missing")
        return
    checks_run += 1
    result = subprocess.run(
        [sys.executable, str(tool), "--check"],
        capture_output=True, text=True, cwd=str(ROOT),
    )
    if result.returncode != 0:
        for line in (result.stdout + result.stderr).splitlines():
            line = line.strip().lstrip("- ").strip()
            if line.startswith("docs: "):
                line = line[len("docs: "):]
            if line and not line.startswith("FAILED:"):
                errors.append(f"docs: {line}")


def check_template_instantiation() -> None:
    """The instantiated templates are current and every form field is carried."""
    global checks_run
    tool = ROOT / "scripts" / "instantiate_template.py"
    values = ROOT / "examples" / "template-instantiation" / "values.yaml"
    fixtures = [
        ("model/fill-maps/charter.fill.yaml", "charter", "charter.md"),
        ("model/fill-maps/business-case.fill.yaml", "business_case", "business-case.md"),
        ("model/fill-maps/kpi-dashboard.fill.yaml", "kpi_dashboard", "kpi-dashboard.md"),
    ]
    if not tool.is_file():
        errors.append("templates: scripts/instantiate_template.py is missing")
        return
    for fill_map, key, name in fixtures:
        checks_run += 1
        map_path = ROOT / fill_map
        out_path = ROOT / "examples" / "template-instantiation" / name
        if not map_path.is_file():
            errors.append(f"templates: {fill_map} is missing")
            continue
        if not out_path.is_file():
            errors.append(f"templates: examples/template-instantiation/{name} is missing")
            continue
        result = subprocess.run(
            [sys.executable, str(tool), "--fill-map", fill_map, "--values", str(values),
             "--key", key, "--out", str(out_path), "--check"],
            capture_output=True, text=True, cwd=str(ROOT),
        )
        if result.returncode != 0:
            detail = (result.stderr or result.stdout).strip().splitlines()
            errors.append(f"templates: {name}: "
                          f"{detail[0] if detail else 'instantiation failed'}")


def check_business_case_model() -> None:
    """The worked business case model is current and carries its range checks."""
    global checks_run
    tool = ROOT / "scripts" / "model_business_case.py"
    input_path = ROOT / "examples" / "business-case-model" / "input.yaml"
    output_path = ROOT / "examples" / "business-case-model" / "model.yaml"
    for path in (tool, input_path, output_path):
        if not path.is_file():
            errors.append(f"business-case: {path.relative_to(ROOT)} is missing")
            return
    checks_run += 1
    result = subprocess.run(
        [sys.executable, str(tool), "--input", str(input_path),
         "--out", str(output_path), "--check"],
        capture_output=True, text=True, cwd=str(ROOT),
    )
    if result.returncode != 0:
        for line in (result.stdout + result.stderr).splitlines():
            line = line.strip()
            if line and not line.startswith("OK:"):
                errors.append(f"business-case: {line}")

    data = yaml.safe_load(output_path.read_text(encoding="utf-8"))
    if data.get("type") != "de:BusinessCaseModel":
        errors.append("business-case: the model does not declare type de:BusinessCaseModel")
    checks_run += 1
    checks_found = data.get("source_range_checks") or []
    if len(checks_found) != 4:
        errors.append("business-case: the model must carry the four section 8.3 range checks")
    for entry in checks_found:
        if entry.get("status") not in ("in-range", "out-of-range", "not-provided"):
            errors.append(f"business-case: range check {entry.get('check')} has status "
                          f"{entry.get('status')!r}")
    ref = data.get("source_reference") or {}
    if ref.get("investment_shift_table") != "de:derived-table-6-4":
        errors.append("business-case: the model does not reference Table 6.4")
    if ref.get("recruitment_to_procurement_table") != "de:derived-table-6-5":
        errors.append("business-case: the model does not reference Table 6.5")


def check_role_taxonomy() -> None:
    """The role taxonomy holds the six Appendix A categories as local concepts."""
    global checks_run
    entities = []
    for path in (ROOT / "entities").rglob("*.yaml"):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if data.get("type") == "DigitalEmployeeRoleCategory":
            entities.append((path, data))
    checks_run += 1
    if len(entities) != 6:
        errors.append(f"role-taxonomy: expected 6 Appendix A role categories, found "
                      f"{len(entities)}")
    for path, data in entities:
        checks_run += 1
        rel = path.relative_to(ROOT)
        metadata = data.get("metadata") or {}
        if metadata.get("classification") != "local-concept-type":
            errors.append(f"role-taxonomy: {rel} classification is "
                          f"{metadata.get('classification')!r}, expected 'local-concept-type'")
        if metadata.get("upstream_role_mapping") != "unverified":
            errors.append(f"role-taxonomy: {rel} upstream_role_mapping is "
                          f"{metadata.get('upstream_role_mapping')!r}, expected 'unverified'")
        if "specification-appendix-a" not in str(metadata.get("source", "")):
            errors.append(f"role-taxonomy: {rel} source is not Appendix A")


def check_cross_catalogue_references() -> None:
    """Run the EGV-013 reference check and the contribution check.

    Two separate scripts, both mechanical, both gating. They are run as
    subprocesses so that a failure in either is a failure of repository
    validation rather than a separate report nobody reads.
    """
    global checks_run
    import subprocess
    for script, label in (
        ("scripts/check_catalog_refs.py", "catalog_ref blocks"),
        ("scripts/check_candidate_contributions.py", "candidate contributions"),
        ("scripts/check_licence_classes.py", "licence class assignment"),
        ("scripts/check_repository_shape.py", "upstream repository shape"),
    ):
        checks_run += 1
        path = ROOT / script
        if not path.is_file():
            errors.append(f"gate: {script} is missing")
            continue
        proc = subprocess.run(
            ["python3", str(path)], capture_output=True, text=True, cwd=ROOT
        )
        if proc.returncode != 0:
            for line in (proc.stdout or "").splitlines():
                if line.startswith("FAILED:"):
                    errors.append(f"gate: {label}: {line[len('FAILED:'):].strip()}")



def check_local_role_category_references() -> None:
    """The model must reference the catalogue's role categories, and they must resolve.

    A reference that no longer resolves is worse than no reference: a reader
    follows it and finds nothing. The check confirms each referenced path
    exists on disk, that the record's id matches, and that the model and the
    catalogue index agree on the population.
    """
    global checks_run
    model_path = ROOT / "model" / "relationships.yaml"
    if not model_path.is_file():
        errors.append("role-category-refs: model/relationships.yaml is missing")
        return
    model = yaml.safe_load(model_path.read_text(encoding="utf-8")) or {}
    block = model.get("local_role_categories") or {}
    records = block.get("records") or []
    if not records:
        errors.append("role-category-refs: the model references no local role categories")
        return

    index_path = ROOT / "CATALOG.yaml"
    indexed = set()
    if index_path.is_file():
        catalog = yaml.safe_load(index_path.read_text(encoding="utf-8")) or {}
        for entry in (catalog.get("catalog") or {}).get("entities") or []:
            if entry.get("id"):
                indexed.add(entry["id"])

    for entry in records:
        checks_run += 1
        rid = entry.get("id")
        path = entry.get("path")
        if not rid or not path:
            errors.append("role-category-refs: a reference is missing an id or a path")
            continue
        target = ROOT / path
        if not target.is_file():
            errors.append(
                f"role-category-refs: {rid} names {path}, which is not on disk"
            )
            continue
        data = yaml.safe_load(target.read_text(encoding="utf-8")) or {}
        if data.get("id") != rid:
            errors.append(
                f"role-category-refs: {path} holds id {data.get('id')!r}, "
                f"not {rid!r}"
            )
        metadata = data.get("metadata") or {}
        if metadata.get("classification") != "local-concept-type":
            errors.append(
                f"role-category-refs: {rid} is not classified as a local concept type"
            )
        if metadata.get("upstream_role_mapping") != "unverified":
            errors.append(
                f"role-category-refs: {rid} claims an upstream role mapping of "
                f"{metadata.get('upstream_role_mapping')!r}; no upstream mapping is "
                "claimed for the role categories"
            )
        if rid not in indexed:
            errors.append(
                f"role-category-refs: {rid} is referenced by the model but is not "
                "listed in CATALOG.yaml"
            )


def main() -> int:
    check_characters_and_embargo()
    check_parse()
    check_image_links()
    check_dna_test()
    check_catalog_entities()
    check_metrics()
    check_examples()
    check_figure_manifest()
    check_traceability()
    check_metamodel_pointer()
    check_autonomy_policy()
    check_liability_matrix()
    check_ingestion()
    check_requisition()
    check_kpi_dashboard()
    check_docs_pipeline()
    check_template_instantiation()
    check_business_case_model()
    check_role_taxonomy()
    check_cross_catalogue_references()
    check_local_role_category_references()
    if errors:
        print(f"FAILED: {len(errors)} problem(s) across {checks_run} checks")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"OK: {checks_run} checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())