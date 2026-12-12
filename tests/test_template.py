import hashlib
import urllib.parse
import json
import pathlib
import re
import subprocess
import tempfile
import unittest
from tools.export_screening import build, check_profile_format, headings, validate_sources

ROOT = pathlib.Path(__file__).resolve().parents[1]
SAMPLE = (ROOT / "personal_preference.example.md").read_text()
INSTRUCTIONS = (ROOT / "screening/AGENTS.md").read_text()
CATALOG = json.loads((ROOT / "config/sources.example.json").read_text())
START = "<!-- SCREENING_EXPORT_START -->"
END = "<!-- SCREENING_EXPORT_END -->"
EMPTY = json.loads(SAMPLE.split(START, 1)[1].split(END, 1)[0].strip().removeprefix("```json").removesuffix("```"))
SYNTHETIC = dict(EMPTY, locations=["Test location"], terms=["Test term"],
                 earliest_start="2027-06-01", latest_end="2027-08-01",
                 degree_level="Test degree", expected_graduation="2028-05",
                 role_priorities=["Robotics"], screening_keywords=["Robotics"],
                 posting_age_days=10)
FILLED = re.sub(r"```json\n.*?\n```", lambda _: "```json\n" + json.dumps(SYNTHETIC, indent=2)
                + "\n```", SAMPLE, flags=re.S)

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

    def test_template_owns_empty_topics_and_keeps_shape(self):
        self.assertTrue(all(value is None or value == [] for value in EMPTY.values()))
        for heading in ("## 1. Role screening rules",
                        "## 2. Application facts and execution",
                        "## 3. Evidence sources and claims",
                        "### 2.4 Reusable application-form answers",
                        "#### Transcript evidence"):
            self.assertIn(heading, headings(SAMPLE))
        check_profile_format(FILLED, SAMPLE)
        for broken in (FILLED.replace("Role screening rules", "Criteria"),
                       FILLED.replace("| Term | Reference |", "")):
            with self.assertRaises(ValueError):
                check_profile_format(broken, SAMPLE)
        rendered = build(FILLED, INSTRUCTIONS)["preferences_markdown"]
        self.assertIn("## 1. Role screening rules", rendered)
        self.assertNotIn("Application facts", rendered)

    def test_readme_prompts_preserve_the_templates(self):
        readme = (ROOT / "README.md").read_text()
        self.assertEqual(sum(line.startswith("> ") for line in readme.splitlines()), 5)
        for instruction in ("short batches", "heading order", "terms table", "export markers",
                            "screening/PUBLISHER.md"):
            self.assertIn(instruction, readme)
        self.assertIn("docs/documentation.md", (ROOT / "AGENTS.md").read_text())

    def test_onboarding_builds_empty_site_before_personalization(self):
        readme = (ROOT / "README.md").read_text()
        steps = re.split(r"(?m)^### [1-5]\. ", readme)[1:]
        self.assertEqual(len(steps), 5)
        self.assertTrue(steps[0].startswith("Codex: build and test your private Application Site"))
        self.assertIn("built-in **Sites** tool", steps[0])
        self.assertIn("don't switch to external hosting", steps[0])
        self.assertIn("Leave production empty", steps[0])
        self.assertIn("site/index.html", steps[0])
        self.assertNotIn("Dot access", steps[0])
        contract = (ROOT / "docs/dashboard.md").read_text()
        self.assertIn("without changing its headings", contract)
        self.assertIn("In test only, add a fake role/source", contract)
        self.assertIn("Run one isolated scheduled check", contract)
        self.assertNotIn("local/sources.json", steps[0])
        self.assertIn("If the connection is pending", steps[1])
        self.assertIn("screening/PUBLISHER.md", steps[1])
        self.assertIn("from Dot cloud", steps[2])
        self.assertIn("Only enable recurring screening after the checks pass", steps[2])
        self.assertIn("do not submit", steps[3])
        self.assertIn("Keep unrelated catalog, schedule and application state unchanged", steps[4])

    def test_site_reference_is_offline_and_data_free(self):
        page = (ROOT / "site/index.html").read_text()
        self.assertIn("Layout reference · sample data only", page)
        self.assertNotRegex(page, r"(?i)https?://|\bfetch\(|localStorage|document\.cookie|<form")
        for item in ("Application tracker.", "Source directory", "Screening preferences",
                     "Candidates added", "Last attempt time", "Last success time"):
            self.assertIn(item, page)
        self.assertEqual(re.findall(r'class="role" aria-label="([^"]+)"', page),
                         ["Active", "Candidates", "On hold", "Excluded", "Submitted"])

    def test_agent_templates_keep_original_section_structure(self):
        expected = {
            "AGENTS.md": ("# Local application agent", "## Workflow",
                          "## Rules and permissions", "## Maintenance"),
            "screening/AGENTS.md": ("# Cloud screening agent", "## Purpose and boundary",
                                    "## Workflow", "## Dashboard measures",
                                    "## Shared operations and recovery"),
        }
        for rel, ordered in expected.items():
            text = (ROOT / rel).read_text()
            self.assertEqual(tuple(headings(text)), ordered)
            self.assertNotRegex(text, r"(?i)yang.sen|liaminus|Four_Tabs_Always_open|/Users/")
        self.assertIn("| When | Decision | Details |", (ROOT / "AGENTS.md").read_text())

    def test_doc_links_exist(self):
        for path in ROOT.rglob("*.md"):
            if any(part in ("local", ".git") for part in path.relative_to(ROOT).parts) or path.name == "personal_preference.md":
                continue
            content = path.read_text()
            if path != ROOT / "AGENTS.md":
                self.assertTrue(headings(content)[1].startswith("## Purpose"), path)
            else:
                self.assertIn("[Workflow](#workflow)", content.split("## Workflow", 1)[0])
            self.assertRegex(content, r"\| Term(?: or symbol)? \|", path)
            for link in re.findall(r"\]\(([^\s)]+)\)", content):
                local, _, anchor = link.partition("#")
                if "://" in local:
                    continue
                target = (path.parent / local) if local else path
                self.assertTrue(target.exists(), f"{path}: {link}")
                if anchor and target.suffix == ".md":
                    slugs = {re.sub(r"[^\w -]", "", title.split(" ", 1)[1].lower()).replace(" ", "-")
                             for title in headings(target.read_text())}
                    self.assertIn(urllib.parse.unquote(anchor), slugs, f"{path}: {link}")

if __name__ == "__main__":
    unittest.main()
