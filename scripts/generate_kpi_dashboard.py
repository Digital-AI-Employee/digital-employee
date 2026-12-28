#!/usr/bin/env python3
"""KPI dashboard generator (MA-A-004).

Reads a Digital Employee instance and emits a KPI dashboard definition: the
five metric groups of Appendix D, each metric paired with its display name
from the appendix and, where the repository declares one, a machine-readable
binding.

What this tool does:

  * pairs the form's field ids with the appendix's metric names by reading the
    appendix headings and bullets, in order, and fails if the counts disagree
    (a drift between the appendix and the form is a build error, not a silent
    mismatch);
  * binds a metric to a repository artefact only where one defines it. The
    augmentation ratio binds to the DECU formula in model/metrics.yaml and the
    human oversight compliance rate binds to the instance's oversight
    reference. Every other metric is emitted with binding: null and a note,
    because the source names these metrics without defining them and this
    repository does not invent definitions;
  * records the instance identity the dashboard belongs to.

What this tool does not do: it does not compute values. The dashboard is a
definition; the numbers come from operation.

Usage:
    python3 scripts/generate_kpi_dashboard.py --instance INSTANCE.yaml --out OUT.yaml
    python3 scripts/generate_kpi_dashboard.py --instance INSTANCE.yaml --out OUT.yaml --check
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
APPENDIX = ROOT / "docs" / "specification" / "specification-appendix-d-kpi-dashboard.md"
FORM = ROOT / "model" / "forms" / "kpi-dashboard.form.yaml"
METRICS = ROOT / "model" / "metrics.yaml"

GROUP_HEADING = re.compile(r"^##\s+(.+?)\s+metrics\s*$", re.M)
GROUP_BULLET = re.compile(r"^-\s+(.+?)\s*$", re.M)

# Group id -> appendix heading, exactly as written.
GROUP_HEADINGS = {
    "productivity": "Productivity",
    "quality": "Quality",
    "employee-experience": "Employee experience",
    "business-impact": "Business impact",
    "risk-and-compliance": "Risk and compliance",
}

# Metrics the repository defines elsewhere. Everything else binds to null.
BINDINGS = {
    "augmentation_ratio_decu_per_fte": {
        "definition_ref": "model/metrics.yaml",
        "metric_id": "de:metric-decu",
        "note": "The ratio's numerator is defined by the DECU formula.",
    },
    "human_oversight_compliance_rate": {
        "instance_field": "human_oversight",
        "note": "Oversight identity comes from the instance; the rate comes from operation.",
    },
}


def load(path: pathlib.Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def appendix_names() -> dict[str, list[str]]:
    """Group id -> metric names, in the order the appendix lists them."""
    text = APPENDIX.read_text(encoding="utf-8")
    headings = [(m.start(), m.group(1)) for m in GROUP_HEADING.finditer(text)]
    names: dict[str, list[str]] = {}
    for index, (start, heading) in enumerate(headings):
        end = headings[index + 1][0] if index + 1 < len(headings) else len(text)
        bullets = GROUP_BULLET.findall(text[start:end])
        joined: list[str] = []
        for bullet in bullets:
            # A bullet may be wrapped onto a second line by the editor; the
            # source has none, so bullets are taken as written.
            joined.append(re.sub(r"\s+", " ", bullet))
        names[heading] = joined
    return names


def build(instance: dict) -> dict:
    form = load(FORM)
    metrics_doc = load(METRICS)
    names = appendix_names()

    groups = []
    for section in form["sections"]:
        gid = section["id"]
        heading = GROUP_HEADINGS.get(gid)
        if heading is None:
            raise SystemExit(f"form section {gid!r} has no appendix heading mapping")
        appendix_metrics = names.get(heading) or []
        fields = section["fields"]
        if len(appendix_metrics) != len(fields):
            raise SystemExit(
                f"group {heading!r}: the appendix lists {len(appendix_metrics)} metrics "
                f"but the form declares {len(fields)} fields; reconcile before generating"
            )
        metrics = []
        for field, name in zip(fields, appendix_metrics):
            binding = BINDINGS.get(field)
            metrics.append({
                "id": field,
                "name": name,
                "binding": binding,
                "binding_note": None if binding else (
                    "Named in Appendix D without a definition. The repository "
                    "declares no machine-readable binding for this metric."
                ),
                "provenance": "source-appendix-d",
            })
        groups.append({"id": gid, "heading": f"{heading} metrics", "metrics": metrics})

    if not instance.get("id"):
        raise SystemExit("the instance has no id")

    return {
        "id": f"de:kpi-dashboard-{instance['id'].split(':')[-1]}",
        "type": "de:KpiDashboardDefinition",
        "name": f"KPI Dashboard Definition - {instance.get('name', instance['id'])}",
        "version": "0.1.0",
        "lifecycle_status": "draft",
        "instance_ref": {
            "id": instance["id"],
            "name": instance.get("name"),
            "type": instance.get("type"),
            "lifecycle_stage": instance.get("lifecycle_stage"),
        },
        "source": {
            "appendix": "docs/specification/specification-appendix-d-kpi-dashboard.md",
            "form": "model/forms/kpi-dashboard.form.yaml",
            "metrics": "model/metrics.yaml",
        },
        "groups": groups,
        "measurement_note": (
            "This is a definition. The source names these metrics; the values "
            "come from operating the instance, not from this file."
        ),
        "provenance": {
            "generated_by": "scripts/generate_kpi_dashboard.py",
            "statement": (
                "Groups and metric names are Appendix D as written. Bindings are "
                "declared only where the repository defines the metric."
            ),
        },
        "references": {
            "decu_metric": "de:metric-decu",
            "hpi_metric": "de:metric-hpi",
            "oq_metric": "de:metric-oq",
            "metrics_doc_has": [m["id"] for m in metrics_doc.get("metrics", [])],
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="KPI dashboard generator")
    ap.add_argument("--instance", required=True, help="Digital Employee instance YAML")
    ap.add_argument("--out", required=True, help="dashboard definition to write or check")
    ap.add_argument("--check", action="store_true", help="verify the committed definition is current")
    args = ap.parse_args()

    definition = build(load(pathlib.Path(args.instance)))
    rendered = yaml.safe_dump(definition, sort_keys=False, allow_unicode=True)

    out_path = pathlib.Path(args.out)
    if args.check:
        if not out_path.is_file():
            print(f"FAILED: {out_path} does not exist")
            return 1
        if out_path.read_text(encoding="utf-8") != rendered:
            print(f"FAILED: {out_path} is stale; regenerate it from {args.instance}")
            return 1
        print(f"OK: {out_path} is current "
              f"({len(definition['groups'])} groups, "
              f"{sum(len(g['metrics']) for g in definition['groups'])} metrics)")
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(rendered, encoding="utf-8")
    print(f"wrote {out_path} "
          f"({len(definition['groups'])} groups, "
          f"{sum(len(g['metrics']) for g in definition['groups'])} metrics, "
          f"{sum(1 for g in definition['groups'] for m in g['metrics'] if m['binding'])} bound)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
