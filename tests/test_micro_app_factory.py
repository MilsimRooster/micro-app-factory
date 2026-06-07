from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "scripts" / "generate_static_app.py"
QA = ROOT / "scripts" / "qa_static_app.py"
RECEIPT = ROOT / "scripts" / "build_receipt.py"


def run_command(args: list[str], cwd: Path = ROOT) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args],
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )


class MicroAppFactoryTests(unittest.TestCase):
    def test_generate_qa_and_receipt_for_utility_app(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            idea = tmp_path / "idea.json"
            idea.write_text(
                json.dumps(
                    {
                        "name": "Writer Habit Tracker",
                        "app_type": "utility",
                        "description": "Track a simple writing habit.",
                        "audience": "writers",
                        "features": ["daily check-in", "streak count"],
                    }
                ),
                encoding="utf-8",
            )

            generated = run_command([str(GENERATOR), "--idea", str(idea), "--out", str(tmp_path)])
            self.assertEqual(generated.returncode, 0, generated.stderr)
            app_dir = tmp_path / "writer-habit-tracker"
            self.assertTrue((app_dir / "index.html").is_file())
            self.assertTrue((app_dir / "assets" / "css" / "styles.css").is_file())
            self.assertTrue((app_dir / "assets" / "js" / "app.js").is_file())

            qa_file = app_dir / "QA_REPORT.md"
            qa = run_command([str(QA), str(app_dir), "--format", "markdown", "--out", str(qa_file)])
            self.assertEqual(qa.returncode, 0, qa.stderr + qa.stdout)
            self.assertIn("Status: **pass**", qa_file.read_text(encoding="utf-8"))

            receipt = run_command([str(RECEIPT), str(app_dir), "--qa", str(qa_file)])
            self.assertEqual(receipt.returncode, 0, receipt.stderr)
            receipt_text = (app_dir / "BUILD_RECEIPT.md").read_text(encoding="utf-8")
            self.assertIn("Writer Habit Tracker", receipt_text)
            self.assertIn("`pass`", receipt_text)

    def test_unsupported_app_type_defaults_to_utility(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            idea = tmp_path / "idea.json"
            idea.write_text(
                json.dumps(
                    {
                        "name": "Odd App",
                        "app_type": "spaceship",
                        "description": "A strange little app.",
                    }
                ),
                encoding="utf-8",
            )
            generated = run_command([str(GENERATOR), "--idea", str(idea), "--out", str(tmp_path)])
            self.assertEqual(generated.returncode, 0, generated.stderr)
            saved = json.loads((tmp_path / "odd-app" / "idea.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["app_type"], "utility")

    def test_qa_fails_when_required_file_is_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            app_dir = Path(tmp)
            (app_dir / "index.html").write_text("<title>x</title>", encoding="utf-8")
            qa = run_command([str(QA), str(app_dir)])
            self.assertEqual(qa.returncode, 1)
            payload = json.loads(qa.stdout)
            self.assertFalse(payload["passed"])
            self.assertIn("assets/css/styles.css", payload["missing_files"])


if __name__ == "__main__":
    unittest.main()
