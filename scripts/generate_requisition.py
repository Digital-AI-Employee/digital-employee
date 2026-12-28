#!/usr/bin/env python3
"""Hybrid requisition generator (MA-A-003).

Reads a requisition input (a role plus a task list) and emits a hybrid
requisition instance: the four components section 8.4 says a hybrid requisition
specifies, the task allocation behind them, and the stakeholder map of
Figure 5.1.

What this tool does, mechanically:

  * aggregates the capability each task requires into the human or the agent
    capability list, according to the assignee the input declares;
  * includes the source baselines from model/forms/hybrid-requisition.form.yaml
    and records, for every capability, whether it is a source baseline, derived
    from a task, or stated locally by the requester;
  * reports which source baselines no task exercises, so the gap is visible;
  * attaches the stakeholder map from model/stakeholder-map.yaml;
  * fails when a component the source requires is absent.

What this tool does not do: it does not decide who should do a task. The
assignee of every task is an input. A tool that assigned work would be making
the procurement decision the requisition exists to inform.

Usage:
    python3 scripts/generate_requisition.py --input in.yaml --out out.yaml
    python3 scripts/generate_requisition.py --input in.yaml --out out.yaml --check
"""
from __future__ import annotations

import argparse
import pathlib
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORM_PATH = ROOT / "model" / "forms" / "hybrid-requisition.form.yaml"
MAP_PATH = ROOT / "model" / "stakeholder-map.yaml"

ASSIGNEES = ("human", "agent", "joint")


def load(path: pathlib.Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def ordered_unique(items: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in items:
        key = item.strip().lower()
        if key and key not in seen:
            seen.add(key)
            out.append(item.strip())
    return out


def build(input_doc: dict) -> tuple[dict, list[str]]:
    form = load(FORM_PATH)
    stakeholder_map = load(MAP_PATH)
    baselines = form["required_baselines"]
    warnings: list[str] = []

    for field in ("id", "name", "role", "purpose"):
        if not input_doc.get(field):
            raise SystemExit(f"input is missing required field {field!r}")

    tasks = input_doc.get("tasks") or []
    if not tasks:
        raise SystemExit("input declares no tasks")

    human_caps: list[str] = list(baselines["human_capabilities_required"])
    agent_caps: list[str] = list(baselines["agent_capabilities_required"])
    delegation: list[str] = list(input_doc.get("delegation_patterns") or [])
    exercised_human: set[str] = set()
    exercised_agent: set[str] = set()

    task_records = []
    for index, task in enumerate(tasks, start=1):
        tid = task.get("id") or f"task-{index}"
        assignee = task.get("assignee")
        if assignee not in ASSIGNEES:
            raise SystemExit(f"task {tid}: assignee must be one of {ASSIGNEES}, got {assignee!r}")
        description = task.get("description")
        if not description:
            raise SystemExit(f"task {tid}: description is required")
        capabilities = task.get("capabilities_required") or []
        if not capabilities:
            raise SystemExit(f"task {tid}: capabilities_required is required")
        for capability in capabilities:
            if assignee in ("human", "joint"):
                human_caps.append(capability)
                exercised_human.add(capability.strip().lower())
            if assignee in ("agent", "joint"):
                agent_caps.append(capability)
                exercised_agent.add(capability.strip().lower())
        if task.get("delegation_pattern"):
            delegation.append(task["delegation_pattern"])
        task_records.append({
            "id": tid,
            "description": description,
            "assignee": assignee,
            "capabilities_required": capabilities,
            "delegation_pattern": task.get("delegation_pattern"),
            "escalation": task.get("escalation"),
        })

    local_human = input_doc.get("human_capabilities_required") or []
    local_agent = input_doc.get("agent_capabilities_required") or []
    human_caps.extend(local_human)
    agent_caps.extend(local_agent)

    escalation = ordered_unique(list(input_doc.get("escalation_protocols") or []))
    feedback = ordered_unique(list(input_doc.get("feedback_mechanisms") or []))
    delegation = ordered_unique(delegation)

    # The source requires the collaboration architecture as three named
    # components. Each must carry content; the source names the components, not
    # what goes in them.
    for component in form["required_components"]["collaboration_architecture"]:
        value = {"delegation_patterns": delegation, "escalation_protocols": escalation,
                 "feedback_mechanisms": feedback}[component]
        if not value:
            raise SystemExit(
                f"{component} is required by section 8.4 and the input supplies none"
            )

    metrics = input_doc.get("joint_performance_metrics") or []
    metric_names = {str(m.get("metric", "")).strip().lower() for m in metrics}
    for required in baselines["joint_performance_metrics"]:
        if required.strip().lower() not in metric_names:
            raise SystemExit(
                f"joint_performance_metrics must include {required!r} (section 8.4)"
            )

    for baseline in baselines["human_capabilities_required"]:
        if baseline.strip().lower() not in exercised_human:
            warnings.append(
                f"human capability baseline {baseline!r} is required by the source "
                f"but no task exercises it"
            )
    for baseline in baselines["agent_capabilities_required"]:
        if baseline.strip().lower() not in exercised_agent:
            warnings.append(
                f"agent capability baseline {baseline!r} is required by the source "
                f"but no task exercises it"
            )

    requisition = {
        "id": input_doc["id"],
        "type": "de:HybridRequisition",
        "name": input_doc["name"],
        "version": input_doc.get("version", "0.1.0"),
        "lifecycle_status": input_doc.get("lifecycle_status", "draft"),
        "role": input_doc["role"],
        "requester_actor_ref": input_doc.get("requester_actor_ref"),
        "purpose": input_doc["purpose"],
        "human_capabilities_required": ordered_unique(human_caps),
        "agent_capabilities_required": ordered_unique(agent_caps),
        "delegation_patterns": delegation,
        "escalation_protocols": escalation,
        "feedback_mechanisms": feedback,
        "joint_performance_metrics": metrics,
        "tasks": task_records,
        "stakeholder_map": {
            "source_figure": stakeholder_map["source"]["figure"],
            "nodes": [n["id"] for n in stakeholder_map["nodes"]],
            "edges": stakeholder_map["edges"],
            "interpretation": stakeholder_map["interpretation"]["statement"],
        },
        "provenance": {
            "generated_by": "scripts/generate_requisition.py",
            "form": form["id"],
            "source_section": form["source"]["section"],
            "source_figure": form["source"]["figure"],
            "baseline_note": (
                "Capability, delegation, escalation, feedback and metric baselines "
                "are the source's own wording from section 8.4. Entries beyond a "
                "baseline come from the requisition input."
            ),
        },
        "baseline_exercise": {
            "human_capabilities_exercised_by_tasks": sorted(exercised_human),
            "agent_capabilities_exercised_by_tasks": sorted(exercised_agent),
        },
    }
    return requisition, warnings


def check_form(requisition: dict) -> list[str]:
    """Every field the form declares must be present in the requisition."""
    form = load(FORM_PATH)
    problems = []
    for section in form["sections"]:
        for field in section["fields"]:
            if requisition.get(field) in (None, "", [], {}):
                problems.append(f"form field {field!r} (section {section['id']}) is empty")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description="Hybrid requisition generator")
    ap.add_argument("--input", required=True, help="requisition input YAML")
    ap.add_argument("--out", required=True, help="requisition instance to write or check")
    ap.add_argument("--check", action="store_true", help="verify the committed instance is current")
    args = ap.parse_args()

    input_path = pathlib.Path(args.input)
    out_path = pathlib.Path(args.out)
    requisition, warnings = build(load(input_path))
    problems = check_form(requisition)

    if problems:
        print(f"FAILED: {len(problems)} form problem(s)")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    rendered = yaml.safe_dump(requisition, sort_keys=False, allow_unicode=True)
    for warning in warnings:
        print(f"warning: {warning}")

    if args.check:
        if not out_path.is_file():
            print(f"FAILED: {out_path} does not exist")
            return 1
        if out_path.read_text(encoding="utf-8") != rendered:
            print(f"FAILED: {out_path} is stale; regenerate it from {input_path}")
            return 1
        print(f"OK: {out_path} is current ({len(requisition['tasks'])} tasks)")
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(rendered, encoding="utf-8")
    print(f"wrote {out_path} ({len(requisition['tasks'])} tasks, "
          f"{len(requisition['human_capabilities_required'])} human capabilities, "
          f"{len(requisition['agent_capabilities_required'])} agent capabilities)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
