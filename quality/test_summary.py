import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from quality.summary import markdown, summarize


class Summary(TestCase):
    def test_partial(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)/"a.json"
            checks = [dict(id="godot",status="passed"),dict(id="geometry",status="failed"),
                      dict(id="roblox",status="not_run")]
            path.write_text(json.dumps(dict(asset_id="a",status="failed",checks=checks)))
            entries = [("test","a",path),("test","b",path.with_name("absent.json"))]
            result = summarize(entries)
            self.assertEqual(result["collections"]["test"]["status"],{"failed":1,"error":1})
            self.assertEqual(result["counts"]["roblox"]["not_run"],1)
            self.assertEqual(result["attention"][0]["evidence"],"assets/a.json")
            self.assertIsNone(result["attention"][1]["evidence"])
            self.assertIn("| geometry |",markdown(result))
            for data in ("{",json.dumps(dict(asset_id="a",status="passed",checks=checks)),
                         json.dumps(dict(asset_id="a",status="failed",checks=checks*2))):
                path.write_text(data)
                self.assertEqual(summarize(entries)["counts"]["invalid_card"]["error"],1)
