import copy
import unittest
from unittest.mock import patch

from quality.baseline import rows
from quality.report import PROFILES, assess, evidence, finding, profile, run, status


class Report(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.key, cls.model = next(x for x in rows() if x[2]["file"].endswith(".glb"))
        _, _, cls.pixel = next(x for x in rows() if x[2]["file"].endswith(".png"))

    def test_hand_tool_profile(self):
        self.assertEqual(profile({"file": "rake.glb", "category": "tool"}), "static")
        with self.assertRaises(KeyError):
            profile({"file": "rake.png", "category": "tool"})

    def test_nested_output(self):
        import tempfile
        from pathlib import Path
        from quality.baseline import write
        with tempfile.TemporaryDirectory() as tmp, patch("quality.baseline.OUT", Path(tmp)):
            write("assets/example.json", {})
            self.assertTrue((Path(tmp)/"assets/example.json").is_file())

    def test_defects(self):
        bad = dict(self.model, license="unknown", sha256="0"*64, dimensions_m=[0]*3)
        report = assess(self.key, bad)
        self.assertEqual(report["status"], "failed")
        self.assertTrue({"license", "dimensions", "digest"} <=
                        {c["id"] for c in report["checks"] if c["status"] == "failed"})
        self.assertEqual(report, assess(self.key, bad))
        self.assertEqual(assess(self.key, dict(bad, category="unknown"))["status"], "error")

    def test_profiles(self):
        for name, required in PROFILES.items():
            record = self.pixel if "pixels" in required else self.model
            report = assess(self.key, dict(record, quality_profile=name))
            self.assertEqual(report["profile"], name)
            self.assertTrue(set(required) <= {c["id"] for c in report["checks"]})
        self.assertRaises(ValueError, profile, dict(self.model, quality_profile="icon"))
        self.assertRaises(ValueError, profile, dict(self.model, quality_profile="unknown"))
        self.assertEqual(assess(self.key, self.model)["status"], "not_run")
        empty = dict(self.model, quality_profile="traversable", collision="none",
                     collision_boxes_m=[])
        self.assertEqual(assess(self.key, empty)["status"], "failed")

    def test_binding(self):
        def stamp(r, engine="test"):
            return evidence(self.key, r, profile(r), engine, {})["fingerprint"]
        r = self.model
        before = stamp(r)
        self.assertEqual(before, stamp(dict(r, description="documentation")))
        self.assertNotEqual(before, stamp(dict(r, collision_boxes_m=[{"size": [1, 2, 3]}])))
        self.assertNotEqual(before, stamp(r, "updated"))
        with patch("quality.report.file_hash", return_value="changed"):
            self.assertNotEqual(before, stamp(r))
        self.assertEqual(before, stamp(copy.deepcopy(r)))

    def test_status(self):
        self.assertEqual(run("test", lambda: 1/0)["status"], "error")
        self.assertEqual(status([]), "not_run")
        self.assertEqual(status([finding("a","passed"),finding("b","warning")]), "warning")
