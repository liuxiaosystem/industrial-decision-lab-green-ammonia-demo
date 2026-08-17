"""Public Lite calculator: basic operating cost only.

This intentionally excludes the private optimization, multi-objective,
sensitivity, risk, carbon, calibration, ontology, and adapter implementations.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "demo" / "data" / "sample_network.json"


def calculate_options(dataset: dict[str, Any], quantity_t: float) -> list[dict[str, Any]]:
    if quantity_t <= 0:
        raise ValueError("quantity_t must be positive")
    results: list[dict[str, Any]] = []
    for port in dataset["ports"]:
        reasons: list[str] = []
        if not port["liquid_ammonia_handling_available"]:
            reasons.append("liquid-ammonia handling unavailable in sample")
        if quantity_t > port["annual_loading_capacity_t"]:
            reasons.append("annual export exceeds sample loading capacity")
        for route in port["routes"]:
            unit_cost = (
                route["distance_km"] * route["rate_cny_per_tkm"]
                + port["port_handling_cost_cny_per_t"]
                + port["sea_transport_cost_cny_per_t"]
            )
            results.append({
                "port_id": port["port_id"],
                "port_name": port["port_name"],
                "mode": route["mode"],
                "feasible": not reasons,
                "unit_operating_cost_cny_per_t": unit_cost if not reasons else None,
                "total_operating_cost_cny": quantity_t * unit_cost if not reasons else None,
                "reasons": tuple(reasons),
            })
    return sorted(
        results,
        key=lambda item: (
            not item["feasible"],
            item["total_operating_cost_cny"] if item["total_operating_cost_cny"] is not None else float("inf"),
            item["port_id"],
            item["mode"],
        ),
    )


def load_dataset(path: str | Path = DEFAULT_DATA) -> dict[str, Any]:
    with Path(path).open(encoding="utf-8") as stream:
        return json.load(stream)


def main() -> None:
    parser = argparse.ArgumentParser(description="IndustrialDecisionLab Lite cost demo")
    parser.add_argument("--quantity", type=float, default=100000, help="annual export in tonnes")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    args = parser.parse_args()
    results = calculate_options(load_dataset(args.data), args.quantity)
    print("port | mode | feasible | unit cost CNY/t | total cost CNY | reason")
    for item in results:
        print(
            f"{item['port_name']} | {item['mode']} | {item['feasible']} | "
            f"{item['unit_operating_cost_cny_per_t'] or '-'} | "
            f"{item['total_operating_cost_cny'] or '-'} | "
            f"{'; '.join(item['reasons']) or '-'}"
        )


if __name__ == "__main__":
    main()

