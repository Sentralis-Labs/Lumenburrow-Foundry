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

    def test_all_registered_paths(self):
        from foundry import catalog, portable_path
        folders = set()
        pixels = set()
        for key, record in catalog().items():
            path = record["file"]
            self.assertTrue(portable_path(path), key)
            if path.endswith(".glb") and path.count("/") == 2:
                folders.add(path.split("/")[1])
            if path.endswith(".png"):
                pixels.add(path.split("/")[1])
        self.assertEqual(pixels, inventory.PIXEL_FOLDERS)
        self.assertEqual(folders, inventory.MODEL_FOLDERS)

    def test_pack_folders(self):
        from foundry import portable_path
        self.assertTrue(portable_path("portable/wayside/water-trough.glb"))
        for path in ("portable/unknown/item.png", "portable/wayfinding/../item.png",
                     "portable/wayfinding/1.png", "portable/wayside/../jug.glb", "portable/unknown/test.glb",
                     "portable/wayfinding/water.glb", "portable/wayside/test.png",
                     "portable/wayside/sub/item.glb", "portable/wayside/test.glb.bak",
                     "portable//test.glb", "portable/wayside/test_1.glb",
                     "/portable/wayside/test.glb", "portable/wayside/test.glb\n"):
            self.assertFalse(portable_path(path), path)
