#!/usr/bin/env python3
"""Business case modeller (MA-A-008).

Reads a cost input for one deployment and emits a business case model: the
human workforce and Digital Employee cost lines side by side, the DECU
capacity of the digital side computed by the formula in model/metrics.yaml,
the CapEx to OpEx composition of each side, and the section 8.3 tables carried
as source reference.

What this tool computes, with the formulas it uses:

  * digital capacity in DECU hours:
        base_agent_hours * task_complexity_factor
        * quality_adjustment * integration_coefficient
    (the DECU formula of model/metrics.yaml; each factor is checked against
    the range that file publishes);
  * three-year totals and net present values per side:
        one_time + sum over years of recurring / (1 + discount_rate) ** year;
  * the annual recurring delta, the three-year saving, the payback period
        one_time_digital / (human_recurring - digital_recurring),
    and the cost per capacity hour on each side;
  * the CapEx to OpEx composition: the recurring share of the three-year
    total on each side.

What this tool does not do: it does not rate an investment category High,
Moderate or Low. Those levels are the source's qualitative treatment (Table
6.4); the tool carries the table as reference and reports the numbers the
input supports. Inputs outside the section 8.3 ranges (Table 6.5) produce
out_of_range checks in the output, not invented compliance.

Usage:
    python3 scripts/model_business_case.py --input in.yaml --out out.yaml
    python3 scripts/model_business_case.py --input in.yaml --out out.yaml --check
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
METRICS_PATH = ROOT / "model" / "metrics.yaml"
TABLE_6_4 = ROOT / "catalog" / "derived" / "tables" / "de-derived-table-6-4.yaml"
TABLE_6_5 = ROOT / "catalog" / "derived" / "tables" / "de-derived-table-6-5.yaml"

DECU_FACTORS = ("base_agent_hours", "task_complexity_factor",
                "quality_adjustment", "integration_coefficient")

# Section 8.3 ranges (Table 6.5), used for checks rather than enforcement.
RANGE_CHECKS = [
    {"field": ("human", "initial_investment"), "low": 10_000, "high": 50_000,
     "source": "Table 6.5, Initial investment, Human hiring"},
    {"field": ("digital", "initial_investment"), "low": 5_000, "high": 25_000,
     "source": "Table 6.5, Initial investment, Digital Employee procurement"},
    {"field": ("human", "time_to_productive_months"), "low": 3, "high": 12,
     "source": "Table 6.5, Time to productive contribution, Human hiring"},
    {"field": ("digital", "time_to_productive_weeks"), "low": 2, "high": 8,
     "source": "Table 6.5, Time to productive contribution, Digital Employee procurement"},
]


def load(path: pathlib.Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def money(x: float) -> float:
    return round(x, 2)


def npv_of_recurring(annual: float, years: int, rate: float) -> float:
    return sum(annual / (1 + rate) ** y for y in range(1, years + 1))


def build(input_doc: dict) -> dict:
    metrics = load(METRICS_PATH)
    decu = next(m for m in metrics["metrics"] if m["id"] == "de:metric-decu")
    ranges = {c["id"]: c.get("range") for c in decu.get("components", [])}

    for field in ("id", "name", "horizon_years", "discount_rate", "currency",
                  "human", "digital"):
        if field not in input_doc:
            raise SystemExit(f"input is missing required field {field!r}")
    years = int(input_doc["horizon_years"])
    rate = float(input_doc["discount_rate"])

    human = input_doc["human"]
    digital = input_doc["digital"]

    # DECU capacity, validated against the ranges metrics.yaml publishes.
    factors = digital.get("decu_factors") or {}
    for name in DECU_FACTORS:
        if name not in factors:
            raise SystemExit(f"digital.decu_factors is missing {name!r}")
        value = float(factors[name])
        published = ranges.get(name)
        if published and not (published[0] <= value <= published[1]):
            raise SystemExit(
                f"decu factor {name} = {value} is outside the range "
                f"{published} published by model/metrics.yaml"
            )
        factors[name] = value
    decu_hours = 1.0
    for name in DECU_FACTORS:
        decu_hours *= factors[name]

    human_one_time = sum(float(c["amount"]) for c in human.get("one_time_costs") or [])
    digital_one_time = sum(float(c["amount"]) for c in digital.get("one_time_costs") or [])
    human_recurring = float(human["fte_count"]) * float(human["loaded_annual_cost_per_fte"])
    digital_recurring = decu_hours * float(digital["cost_per_decu_hour"])
    human_capacity = float(human["fte_count"]) * float(human["annual_productive_hours_per_fte"])

    human_total = human_one_time + human_recurring * years
    digital_total = digital_one_time + digital_recurring * years
    human_npv = human_one_time + npv_of_recurring(human_recurring, years, rate)
    digital_npv = digital_one_time + npv_of_recurring(digital_recurring, years, rate)

    annual_delta = human_recurring - digital_recurring
    payback = (digital_one_time / annual_delta) if annual_delta > 0 else None

    range_checks = []
    for check in RANGE_CHECKS:
        side, key = check["field"]
        holder = human if side == "human" else digital
        if key == "initial_investment":
            value = human_one_time if side == "human" else digital_one_time
        else:
            value = holder.get(key)
        status = "not-provided" if value is None else (
            "in-range" if check["low"] <= float(value) <= check["high"] else "out-of-range")
        range_checks.append({
            "check": f"{side} {key}",
            "value": value,
            "source_range": [check["low"], check["high"]],
            "status": status,
            "source": check["source"],
        })

    return {
        "id": input_doc["id"],
        "type": "de:BusinessCaseModel",
        "name": input_doc["name"],
        "version": "0.1.0",
        "lifecycle_status": "draft",
        "instance_ref": input_doc.get("instance_ref"),
        "assumptions": {
            "horizon_years": years,
            "discount_rate": rate,
            "currency": input_doc["currency"],
            "human": human,
            "digital": digital,
        },
        "capacity": {
            "digital_decu_hours_per_year": money(decu_hours),
            "digital_decu_formula": decu["formula"],
            "human_productive_hours_per_year": money(human_capacity),
            "coverage_ratio_digital_over_human": (
                round(decu_hours / human_capacity, 4) if human_capacity else None),
        },
        "costs": {
            "human": {
                "one_time": money(human_one_time),
                "annual_recurring": money(human_recurring),
                "three_year_total": money(human_total),
                "three_year_npv": money(human_npv),
                "cost_per_capacity_hour": (
                    money(human_recurring / human_capacity) if human_capacity else None),
            },
            "digital": {
                "one_time": money(digital_one_time),
                "annual_recurring": money(digital_recurring),
                "three_year_total": money(digital_total),
                "three_year_npv": money(digital_npv),
                "cost_per_capacity_hour": money(digital_recurring / decu_hours),
            },
        },
        "comparison": {
            "annual_recurring_delta": money(annual_delta),
            "three_year_saving": money(human_total - digital_total),
            "three_year_npv_saving": money(human_npv - digital_npv),
            "payback_years": round(payback, 2) if payback is not None else None,
            "payback_note": None if payback is not None else (
                "No payback: the digital recurring line is not cheaper than the "
                "human recurring line in this input."),
        },
        "capex_opex": {
            "human": {
                "one_time_share": round(human_one_time / human_total, 4) if human_total else None,
                "recurring_share": round(human_recurring * years / human_total, 4) if human_total else None,
            },
            "digital": {
                "one_time_share": round(digital_one_time / digital_total, 4) if digital_total else None,
                "recurring_share": round(digital_recurring * years / digital_total, 4) if digital_total else None,
            },
            "source_treatment": (
                "Section 8.3: the CapEx to OpEx shift improves financial "
                "flexibility but requires new budgeting approaches, capital "
                "allocation frameworks, and performance metrics."
            ),
        },
        "source_range_checks": range_checks,
        "source_reference": {
            "investment_shift_table": "de:derived-table-6-4",
            "recruitment_to_procurement_table": "de:derived-table-6-5",
            "decu_metric": "de:metric-decu",
            "section": "docs/specification/specification-section-08-market-and-procurement.md#83-investment-and-cost-models",
        },
        "provenance": {
            "generated_by": "scripts/model_business_case.py",
            "statement": (
                "Every number here is arithmetic on the assumptions above. The "
                "qualitative levels of Table 6.4 are the source's and are not "
                "derived from these numbers."
            ),
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Business case modeller")
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for path in (TABLE_6_4, TABLE_6_5):
        if not path.is_file():
            raise SystemExit(
                f"{path.relative_to(ROOT)} is missing; run scripts/ingest_specification.py"
            )

    model = build(load(pathlib.Path(args.input)))
    rendered = yaml.safe_dump(model, sort_keys=False, allow_unicode=True)

    out_path = pathlib.Path(args.out)
    if args.check:
        if not out_path.is_file():
            print(f"FAILED: {out_path} does not exist")
            return 1
        if out_path.read_text(encoding="utf-8") != rendered:
            print(f"FAILED: {out_path} is stale; regenerate it from {args.input}")
            return 1
        print(f"OK: {out_path} is current "
              f"(payback {model['comparison']['payback_years']} years)")
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(rendered, encoding="utf-8")
    print(f"wrote {out_path} "
          f"(payback {model['comparison']['payback_years']} years, "
          f"three-year saving {model['comparison']['three_year_saving']} "
          f"{model['assumptions']['currency']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
