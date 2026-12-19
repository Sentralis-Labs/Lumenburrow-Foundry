"""Named contact checks for the reviewed elevated assemblies."""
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
            "amberveil": {"divan": (38,[(i,i+j) for i in (3,14,25) for j in range(1,9)]
                                      + [(34,35),(36,37)])},
            "eastbank": {"mapboard": (21,[(7,18)]),
                         "picnic": (38,[(i,j) for i in (24,25) for j in range(26,36,2)]
                                    + [(3,24),(7,24),(15,25),(19,25)])},
            "larkmaze": {"arch": (34,[(26,33)]),
                         "seat": (39,[(i,j) for i in (35,36) for j in range(30,35)])},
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
                        groups = islands(parts)
                        if (name,slug) == ("eastbank","picnic"):
                            # The table and the pavilion stand independently.
                            self.assertEqual(len(groups),2)
                            self.assertFalse(any(0 in g and 24 in g for g in groups))
                            self.assertTrue(all(min(parts[i].bounds[2][0] for i in g) <= .001 for g in groups))
                        else:
                            self.assertEqual(len(groups),1)
                        for i,j in pairs:
                            self.assertLessEqual(separation(parts[i],parts[j],.001),.001,(i,j))
        finally:
            mesh.faces.clear()
            mesh.palette[:] = palette
