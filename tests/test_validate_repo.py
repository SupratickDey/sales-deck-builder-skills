import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_repo import validate_repository


class ValidateRepositoryTests(unittest.TestCase):
    def test_accepts_complete_repository_scaffold(self):
        root = Path(__file__).resolve().parents[1]

        self.assertEqual(validate_repository(root), [])

    def test_reports_missing_required_files(self):
        with tempfile.TemporaryDirectory() as directory:
            errors = validate_repository(Path(directory))

        self.assertTrue(any("README.md" in error for error in errors))
        self.assertTrue(any("gemini-extension.json" in error for error in errors))

    def test_reports_invalid_agent_component_paths_without_crashing(self):
        source = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            shutil.copytree(
                source,
                root,
                ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "*.pyc"),
            )
            manifest_path = root / ".claude-plugin/plugin.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["agents"] = "./agents/"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            errors = validate_repository(root)

        self.assertTrue(any("agent path must name an existing file" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
