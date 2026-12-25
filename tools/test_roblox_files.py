import json
from pathlib import Path
from unittest import TestCase

from tools.roblox_files import inspect


class StaticProfile(TestCase):
    def test_current_bytes_and_invalid_metadata(self):
        row = json.loads(Path("catalog/assets.json").read_text())["cinderfair.fence"]
        self.assertEqual(inspect(row)["proxy_count"],1)
        for patch in (dict(sha256="0"*64), dict(triangles=20001), dict(pivot="center"),
                      dict(rig="bones"), dict(dimensions_m=[1,1,1]), dict(scale_m=.01),
                      dict(collision_boxes_m=[dict(center=[0,0,0],size=[1,0,1])])):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                inspect(row | patch)
