import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class StaticDemoTests(unittest.TestCase):
    def test_pages_entry_and_assets_exist(self) -> None:
        index = (ROOT / "demo" / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="styles.css"', index)
        self.assertIn('src="app.js"', index)
        self.assertTrue((ROOT / "demo" / "styles.css").is_file())
        self.assertTrue((ROOT / "demo" / "app.js").is_file())
        self.assertTrue((ROOT / "demo" / "data" / "sample_network.json").is_file())

    def test_pages_workflow_publishes_demo_only(self) -> None:
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("path: demo", workflow)
        self.assertNotIn("path: .\n", workflow)


if __name__ == "__main__":
    unittest.main()

