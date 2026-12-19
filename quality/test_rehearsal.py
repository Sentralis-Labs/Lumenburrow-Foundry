import unittest

from quality.rehearsal import plan
from quality.stages import impact


class Dependencies(unittest.TestCase):
    def test_changes(self):
        graph = plan({"item":{"file":"item.glb","preview":"item.png"}})
        self.assertEqual(impact(graph,["tools/render.py"]),
                         {"render","visual","evidence","package","distribution"})
        self.assertEqual(impact(graph,["engines/godot/collection.gd"]),
                         {"engine","evidence","package","distribution"})
        self.assertEqual(impact(graph,["README.md"]),set())
        self.assertEqual(len(impact(graph,["source/mesh.py"])),9)
        self.assertEqual(len(impact(graph,["unknown.py"])),10)

    def test_separate_families(self):
        from quality.rehearsal import PACKS
        from tools.inventory import read
        self.assertRaises(ValueError,plan,{},"../other")
        for name in PACKS:
            catalog = f"catalog/{name}.json"
            graph = plan(read(catalog),name)
            self.assertEqual(len(graph),10)
            self.assertIn(catalog,graph[0].inputs)
            self.assertIn(f"source/{name}.py",graph[0].inputs)
            self.assertEqual(len(impact(graph,{catalog})),10)
            self.assertEqual(impact(graph,{"tools/review_png.py"}),{"package","distribution"})
