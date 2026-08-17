import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from basic_cost import calculate_options, load_dataset  # noqa: E402


class BasicCostTests(unittest.TestCase):
    def setUp(self) -> None:
        self.dataset = load_dataset()

    def test_unavailable_ammonia_port_is_infeasible(self) -> None:
        results = calculate_options(self.dataset, 100000)
        yingkou = [item for item in results if item["port_id"] == "DEMO-YIK"]
        self.assertTrue(yingkou)
        self.assertTrue(all(not item["feasible"] for item in yingkou))

    def test_longer_distance_increases_cost_with_same_rate(self) -> None:
        short = {"ports": [{
            "port_id": "A", "port_name": "A", "liquid_ammonia_handling_available": True,
            "annual_loading_capacity_t": 200000, "port_handling_cost_cny_per_t": 0,
            "sea_transport_cost_cny_per_t": 0,
            "routes": [{"mode": "rail", "distance_km": 100, "rate_cny_per_tkm": 1}],
        }]}
        long = {"ports": [{**short["ports"][0], "routes": [{"mode": "rail", "distance_km": 200, "rate_cny_per_tkm": 1}]}]}
        self.assertLess(
            calculate_options(short, 1000)[0]["total_operating_cost_cny"],
            calculate_options(long, 1000)[0]["total_operating_cost_cny"],
        )

    def test_capacity_is_a_hard_constraint(self) -> None:
        results = calculate_options(self.dataset, 180000)
        tianjin = [item for item in results if item["port_id"] == "DEMO-TSN"]
        self.assertTrue(all(not item["feasible"] for item in tianjin))

    def test_results_are_deterministic(self) -> None:
        self.assertEqual(calculate_options(self.dataset, 100000), calculate_options(self.dataset, 100000))


if __name__ == "__main__":
    unittest.main()

