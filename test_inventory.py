import json
import unittest
from unittest.mock import patch

from tools import inventory


class InventoryTests(unittest.TestCase):
    def test_duplicate_id(self):
        with self.assertRaisesRegex(ValueError, "Duplicate JSON"):
            json.loads('{"x": {}, "x": {}}', object_pairs_hook=inventory.unique)

    def test_collision_and_drift(self):
        with self.assertRaisesRegex(ValueError, "claimed"):
            inventory.claim({"crate.glb": "crate"}, "crate.glb", "cart")
        for actual in (set(), {"crate.glb", "extra.glb"}):
            with self.assertRaisesRegex(ValueError, "Portable"):
                inventory.same("Portable", {"crate.glb"}, actual)

    def test_stale_record(self):
        original = inventory.read

        def stale(path):
            data = original(path)
            if str(path) == "catalog/assets.json":
                next(iter(data.values()))["sha256"] = "0"*64
            return data

        with patch.object(inventory, "read", stale):
            with self.assertRaisesRegex(ValueError, "Stale digest"):
                inventory.audit("https://example.invalid/")
