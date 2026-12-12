import hashlib
import json
import pathlib
import re
import subprocess
import tempfile
import unittest
from tools.export_screening import build, validate_sources

ROOT = pathlib.Path(__file__).resolve().parents[1]
SAMPLE = (ROOT / "personal_preference.example.md").read_text()
INSTRUCTIONS = (ROOT / "screening/AGENTS.md").read_text()
CATALOG = json.loads((ROOT / "config/sources.example.json").read_text())
FILLED = (SAMPLE.replace("REPLACE_ME", "Robotics")
          .replace("YYYY-MM-DD", "2027-06-01")
          .replace("YYYY-MM", "2028-05"))

class TemplateTest(unittest.TestCase):
    def test_seed_and_protected_sources(self):
        rows = validate_sources(CATALOG)
        self.assertEqual(len(rows), 37)
        self.assertEqual(sum(r["mode"] == "recommendations_and_search" for r in rows), 3)
        self.assertEqual(sum(r["mode"] == "gmail_alerts" for r in rows), 1)

    def test_export_does_not_include_private_text(self):
        package = build(FILLED + "\napplicant@example.test", INSTRUCTIONS)
        self.assertNotIn("applicant@", json.dumps(package))
        for field in ("preferences", "instructions"):
            expected = hashlib.sha256(package[f"{field}_markdown"].encode()).hexdigest()
            self.assertEqual(package[f"{field}_sha256"], expected)

    def test_reject_unfilled_and_private_fields(self):
        for bad in (SAMPLE, FILLED.replace('"Robotics"', '"applicant@example.test"'),
                    FILLED.replace('"posting_age_days": 10', '"posting_age_days": 10, "contact": "x"'),
                    FILLED.replace('"posting_age_days": 10', '"posting_age_days": 10, "posting_age_days": 11')):
            with self.subTest(bad=bad[:25]), self.assertRaises(ValueError):
                build(bad, INSTRUCTIONS)

    def test_cli_synthetic_end_to_end(self):
        with tempfile.TemporaryDirectory() as folder:
            base = pathlib.Path(folder)
            (base / "screening").mkdir()
            (base / "local").mkdir()
            (base / "personal_preference.md").write_text(FILLED + "\nprivate@example.test")
            (base / "screening/AGENTS.md").write_text(INSTRUCTIONS)
            (base / "local/sources.json").write_text(json.dumps(CATALOG))
            subprocess.run(["python3", str(ROOT / "tools/export_screening.py"), "--root", folder],
                           check=True, capture_output=True)
            self.assertNotIn("private@", (base / "local/screening-package.json").read_text())

    def test_doc_links_exist(self):
        for rel in ["README.md", "AGENTS.md", "docs/application.md", "screening/AGENTS.md", "screening/PUBLISHER.md"]:
            path = ROOT / rel
            for link in re.findall(r"\]\(([^\s)]+)\)", path.read_text()):
                local = link.split("#")[0]
                if local and "://" not in local:
                    self.assertTrue((path.parent / local).exists(), f"{rel}: {link}")

if __name__ == "__main__":
    unittest.main()
