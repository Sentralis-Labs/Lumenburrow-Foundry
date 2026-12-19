"""Named contact checks for the first elevated-group review batch."""
from importlib import import_module
from pathlib import Path
from unittest import TestCase

from quality.geometry import capture, separation
from quality.trace_library import islands
from source import mesh


class Fittings(TestCase):
    def test_named_contacts(self):
        cases = {
            "limebar": {"chair": (20,[(i,j) for i in (6,13) for j in range(14,18)])},
            "tallowquay": {"chest": (12,[(1,11),(8,11),(9,11),(10,11)])},
            "bellrun": {"engine": (57,[(3,56)]),
                        "ladder": (66,[(i,j) for i in (0,18) for j in range(63,66)])},
        }
        palette = mesh.palette[:]
        try:
            for name,items in cases.items():
                mesh.palette[:] = palette
                module = import_module("source."+name)
                for slug,(n,pairs) in items.items():
                    with self.subTest(pack=name,slug=slug):
                        parts = capture(getattr(module,slug))
                        data,_,_ = mesh.export(slug)
                        self.assertEqual(data,Path(f"portable/{name}/{slug}.glb").read_bytes())
                        self.assertEqual(len(parts),n)
                        self.assertEqual(len(islands(parts)),1)
                        for i,j in pairs:
                            self.assertLessEqual(separation(parts[i],parts[j],.001),.001,(i,j))
        finally:
            mesh.faces.clear()
            mesh.palette[:] = palette
