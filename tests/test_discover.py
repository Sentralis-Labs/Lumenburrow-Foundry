import hashlib
import json
import subprocess
import sys
import unittest

import discover
from tools.inventory import COLLECTIONS


def cli(*args):
    return subprocess.run([sys.executable, "discover.py", *args], capture_output=True, text=True)


class DiscoveryTests(unittest.TestCase):
    def test_coverage(self):
        index = discover.collections()
        self.assertEqual(set(index), set(COLLECTIONS))
        ids = set()
        for key, (filename, _) in COLLECTIONS.items():
            self.assertEqual(index[key]["catalog"], "catalog/" + filename)
            entries = discover.read(index[key]["catalog"])
            self.assertTrue(entries)
            for uid in entries:
                self.assertTrue(uid.startswith(key + "."), uid)
                self.assertNotIn(uid, ids)
                ids.add(uid)
        self.assertEqual(discover.search()["total"], len(ids))
        print(f"Indexed {len(ids)} assets across {len(index)} collections")

    def test_examples(self):
        for args, uid, path in [
            (["medieval crate", "--style", "classic", "--format", "glb", "--limit", "3"],
             "cinderfair.crate", "portable/crate.glb"),
            (["inn", "--collection", "wayfinding", "--target", "godot-2d", "--format", "png"],
             "wayfinding.inn", "portable/wayfinding/inn.png"),
        ]:
            run = cli(*args)
            self.assertEqual(run.returncode, 0, run.stderr)
            results = json.loads(run.stdout)["results"]
            item = next(row for row in results if row["id"] == uid)
            record = item["asset"]
            self.assertEqual(record, discover.read(item["catalog"])[uid])
            self.assertEqual(record["file"], path)
            self.assertEqual(record["license"], "CC0-1.0")
            self.assertEqual(record["sha256"], hashlib.sha256((discover.ROOT / path).read_bytes()).hexdigest())

    def test_filters_and_ranking(self):
        item = discover.search("CINDERFAIR.CRATE", target="roblox", limit=1)["results"][0]
        self.assertEqual(item["id"], "cinderfair.crate")
        self.assertEqual(item["asset"]["tested"], discover.read(item["catalog"])[item["id"]]["tested"])
        self.assertEqual(discover.search(collection="wayfinding", fmt="glb")["total"], 0)
        self.assertEqual(discover.search(collection="wayfinding", target="godot-3d")["results"], [])

    def test_pagination(self):
        subset = dict(collection="wayfinding")
        page = discover.search(**subset, limit=2)
        self.assertEqual(page["results"][1:], discover.search(**subset, offset=1, limit=1)["results"])
        for args in [("--limit", "0"), ("--limit", "101"), ("--offset", "-1"), ("!!!",)]:
            self.assertEqual(cli(*args).returncode, 2)
