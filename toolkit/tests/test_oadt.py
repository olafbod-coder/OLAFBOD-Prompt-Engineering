import json
import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from oadt import PromptStore


class PromptStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "data" / "prompts.json"
        self.store = PromptStore(self.data_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_missing_file_loads_empty_library(self):
        self.assertEqual(self.store.load(), [])

    def test_add_and_find_prompt(self):
        saved = self.store.add("Python Helper", "Coding", "Explains code", "Explain {code}")
        self.assertEqual(saved["id"], "python-helper")
        self.assertEqual(self.store.find("python-helper"), saved)

    def test_duplicate_titles_get_unique_ids(self):
        first = self.store.add("Quick Guide", "learning", "First", "Template one")
        second = self.store.add("Quick Guide", "learning", "Second", "Template two")
        self.assertEqual(first["id"], "quick-guide")
        self.assertEqual(second["id"], "quick-guide-2")

    def test_search_is_case_insensitive(self):
        self.store.add("Python Helper", "Coding", "Explains code", "Explain {code}")
        self.assertEqual(len(self.store.search("PYTHON")), 1)

    def test_empty_required_field_is_rejected(self):
        with self.assertRaises(ValueError):
            self.store.add("Title", "coding", "", "Template")

    def test_invalid_json_is_reported(self):
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self.data_file.write_text("{invalid", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.store.load()

    def test_library_must_be_a_list(self):
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self.data_file.write_text(json.dumps({"prompt": "wrong shape"}), encoding="utf-8")
        with self.assertRaises(ValueError):
            self.store.load()


if __name__ == "__main__":
    unittest.main()
