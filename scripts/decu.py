#!/usr/bin/env python3
"""DECU and HPI calculator (MA-A-002).

Reads component ranges from model/metrics.yaml so the specification stays the
single source of truth, then computes:

    DECU = base_agent_hours * task_complexity_factor
           * quality_adjustment * integration_coefficient

    HPI  = (human_output_score * digital_output_score * synergy_factor)
           / (human_hours + decu_equivalent)

Usage:
    python3 scripts/decu.py --base-hours 8 --complexity 1.5 --quality 1.0 --integration 1.2
    python3 scripts/decu.py --demo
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
METRICS = ROOT / "model" / "metrics.yaml"


def load_metrics() -> dict:
    with METRICS.open(encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    by_acronym = {m["acronym"]: m for m in data["metrics"]}
    return by_acronym


def component_range(metric: dict, component_id: str):
    for comp in metric["components"]:
        if comp["id"] == component_id:
            return comp.get("range")
    raise KeyError(component_id)


def check_range(name: str, value: float, rng) -> None:
    if rng is None:
        return
    low, high = rng
    if not (low <= value <= high):
        print(f"  warning: {name}={value} is outside the specification range [{low}, {high}]",
              file=sys.stderr)


def decu(metrics: dict, base_hours: float, complexity: float, quality: float,
         integration: float) -> float:
    m = metrics["DECU"]
    check_range("task_complexity_factor", complexity, component_range(m, "task_complexity_factor"))
    check_range("quality_adjustment", quality, component_range(m, "quality_adjustment"))
    check_range("integration_coefficient", integration, component_range(m, "integration_coefficient"))
    return base_hours * complexity * quality * integration


def hpi(metrics: dict, human_output: float, digital_output: float, synergy: float,
        human_hours: float, decu_equivalent: float) -> float:
    m = metrics["HPI"]
    check_range("synergy_factor", synergy, component_range(m, "synergy_factor"))
    denominator = human_hours + decu_equivalent
    if denominator <= 0:
        raise ValueError("human_hours + decu_equivalent must be positive")
    return (human_output * digital_output * synergy) / denominator


def main() -> int:
    ap = argparse.ArgumentParser(description="DECU and HPI calculator")
    ap.add_argument("--base-hours", type=float, default=1.0)
    ap.add_argument("--complexity", type=float, default=1.0)
    ap.add_argument("--quality", type=float, default=1.0)
    ap.add_argument("--integration", type=float, default=1.0)
    ap.add_argument("--human-output", type=float)
    ap.add_argument("--digital-output", type=float)
    ap.add_argument("--synergy", type=float, default=1.5)
    ap.add_argument("--human-hours", type=float)
    ap.add_argument("--demo", action="store_true")
    args = ap.parse_args()

    metrics = load_metrics()
    print(f"Loaded {len(metrics)} metric definitions from {METRICS.relative_to(ROOT)}")

    if args.demo:
        cases = [
            ("Simple, shallow integration", 8.0, 0.5, 1.0, 0.6),
            ("Baseline", 8.0, 1.0, 1.0, 1.0),
            ("Complex, deep integration, high quality", 8.0, 2.0, 1.2, 1.4),
        ]
        for label, bh, cx, q, ic in cases:
            value = decu(metrics, bh, cx, q, ic)
            print(f"  DECU [{label}]: {value:.2f} human-hour equivalents "
                  f"(hours={bh}, complexity={cx}, quality={q}, integration={ic})")
        h = hpi(metrics, human_output=1.0, digital_output=1.0, synergy=1.5,
                human_hours=6.0, decu_equivalent=decu(metrics, 8.0, 1.0, 1.0, 1.0))
        print(f"  HPI [6 human hours + 8 DECU, synergy 1.5]: {h:.4f}")
        return 0

    value = decu(metrics, args.base_hours, args.complexity, args.quality, args.integration)
    print(f"DECU: {value:.4f} human-hour equivalents")

    if args.human_output is not None and args.digital_output is not None and args.human_hours is not None:
        result = hpi(metrics, args.human_output, args.digital_output, args.synergy,
                     args.human_hours, value)
        print(f"HPI:  {result:.4f} output per capacity unit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
