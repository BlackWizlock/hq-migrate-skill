"""Run with python3 -B -m unittest discover -s tests."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "axis-learn" / "scripts" / "check.py"


class Learn(unittest.TestCase):
    def call(self, data, ok=True):
        raw = data if isinstance(data, bytes) else json.dumps(data).encode()
        with tempfile.TemporaryDirectory() as cwd:
            proc = subprocess.run([sys.executable, "-I", "-B", str(TOOL)],
                                  input=raw, cwd=cwd, capture_output=True, timeout=5)
            self.assertEqual(list(Path(cwd).iterdir()), [])
        self.assertEqual(proc.returncode, 0 if ok else 2, proc.stderr)
        result = json.loads(proc.stdout)
        if not ok:
            self.assertEqual(set(result), {"error"})
        return result

    def test_skill(self):
        self.assertTrue((ROOT / "axis-learn" / "SKILL.md").is_file())

    def test_fields(self):
        data = dict(v=1, op="fields", mapping={"due": "Сдать", "n": "Кол."},
                    rows=[{"Встреча": "12", "Сдать": "", "Кол.": 0},
                          {"Сдать": "12", "Кол.": None}, {}])
        self.assertEqual(self.call(data)["states"], [
            {"due": "empty", "n": "present"}, {"due": "present", "n": "null"},
            {"due": "absent", "n": "absent"}])

    def test_metrics(self):
        rows = [["a", "repeat"], ["a", "repeat"], ["b", "unknown"], ["c", "pass"]]
        self.assertEqual(self.call(dict(v=1, op="verify", events=rows)),
                         dict(duplicates=1, unknown=1, repeats=1, evaluated=2))
        self.call(dict(v=1, op="verify", events=rows + [["a", "pass"]]), False)

    def test_bind_revision(self):
        before = "\ufeff# Проект\r\ndraft\r\n"
        data = dict(v=1, op="preview", project="A", path="notes/rule.md",
                    source="rev1", before=before, old="draft", new="ok")
        result = self.call(data)
        after = "\ufeff# Проект\r\nok\r\n"
        self.assertEqual(result["after_sha256"], hashlib.sha256(after.encode()).hexdigest())
        self.assertNotIn("Проект", str(result))
        reviewed = dict(data, expected=result["digest"])
        self.assertEqual(self.call(reviewed)["digest"], result["digest"])
        for key, value in [("project", "B"), ("path", "other.md"), ("new", "OK"),
                           ("source", "rev2"), ("before", before.rstrip())]:
            self.call({**reviewed, key: value}, False)
        for value in ["draftdraft", "draft and draft", "missing", ""]:
            self.call(dict(data, before=value), False)
        for path in ["../x.md", "/x.md", r"C:\x.md", "a/./b.md", "x\n.md"]:
            self.call(dict(data, path=path), False)

    def test_create(self):
        data = dict(v=1, op="preview", project="P", source="e1", path="x.md",
                    before=None, old="", new="text")
        self.assertIsNone(self.call(data)["before_sha256"])
        self.assertNotEqual(self.call(data)["digest"], self.call(dict(data, before=""))["digest"])
        self.call(dict(data, before="existing"), False)

    def test_mapping_and_output_size(self):
        data = dict(v=1, op="fields", mapping={"x": "key"}, rows=[{"key": False}, {"key": " "}])
        self.assertEqual(self.call(data)["states"], [{"x": "present"}, {"x": "present"}])
        self.call(dict(data, mapping={"a" * 2000: "key"}, rows=[{}] * 200), False)

    def test_malformed(self):
        for raw in [b'{"v":1,"v":1}', b'\xff', b'[]', b'x'*70000,
                    {"v": True, "op": "verify", "events": []},
                    {"v": 1, "op": "fields", "mapping": {"a":"A","b":"A"}, "rows":[{}]}]:
            self.call(raw, False)
