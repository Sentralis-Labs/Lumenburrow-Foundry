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
