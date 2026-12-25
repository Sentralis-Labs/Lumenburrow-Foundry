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
            "chordstead": {"harmonium": (56,[(i,i+1) for j in (2,11) for i in range(j,j+6)])},
            "crimsoncrate": {"chute": (32,[(i,j) for i in (6,7) for j in range(8,17)])},
            "crosswalk": {"shelter": (32,[(4,19),(12,19),(19,20)])},
            "burloak": {"mill": (19,[(1,2),(1,3)])},
            "caneshade": {"bundle": (35,[(15,3),(15,6),(27,0),(29,21),(31,9),(33,24)])},
            "cantorwell": {"stalls": (52,[(0,i) for i in (25,26,38,50)])},
            "capcellar": {"screen": (35,[(27,23),(29,21),(31,24),(33,22)])},
            "chimehall": {"entry": (43,[(28,18),(40,30)])},
            "chipglaze": {"drawers": (50,[(i,i-2) for i in range(3,49,3)])},
            "braidvale": {
                "shade": (63,[(9,20+2*i) for i in range(21)]
                           + [(19,21+2*i) for i in range(21)]),
                "strip": (19,[(6,7),(7,18)] + [(6,8+2*i) for i in range(5)])},
            "brinebreak": {"stern": (40,[(base+i,base+i+1) for base in (2,13) for i in range(4)])},
            "brinecot": {"loft": (82,[(0,6),(3,6)]
                                  + [(i,i+1) for i in (8,11,16,22,27,33,38,44,49,55,60,66,71,77)])},
            "brinehook": {"nets": (46,[(15,30+2*i) for i in range(8)]
                                  + [(18,31+2*i) for i in range(8)])},
            "ashlaunder": {"hearth": (11,[(0,i) for i in range(7,11)])},
            "bellowsrest": {"shutter": (29,[(i,j) for base in (0,14)
                                           for i in (base+6,base+10)
                                           for j in range(base+2,base+6)] + [(2,28),(16,28)])},
            "bellreach": {"bay": (21,[(4,9),(14,19),(9,20),(19,20)])},
            "blindwater": {"trap": (75,[(48,72),(51,72),(72,73),(73,74)])},
            "boltloft": {"battens": (44,[(2+2*i,20+6*i) for i in range(4)]
                                     + [(12+2*i,21+6*i) for i in range(4)])},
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
            "apronlight": {"gate": (22,[(i,i+j) for i in (0,11) for j in (8,9,10)]),
                           "measure": (19,[(8,11),(8,12)])},
            "ashmend": {"breach": (31,[(i,i+1) for base in (0,9) for i in range(base,base+7)]),
                        "scaffold": (55,[(0,37)] + [(37,i) for i in range(32,37)]
                                     + [(i,j) for i in (38,39) for j in range(46,51)])},
            "catkinrail": {"hamper": (35,[(0,21),(0,27),(21,22),(27,28)]),
                           "terminus": (12,[(7,i) for i in (1,2,4,5)])},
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
                        # Each pair of independent structures has two grounded groups.
                        independent = {("eastbank","picnic"):24, ("apronlight","gate"):11,
                                       ("ashmend","scaffold"):38, ("crosswalk","shelter"):4}
                        if (name,slug) in independent:
                            second = independent[name,slug]
                            self.assertEqual(len(groups),2)
                            self.assertFalse(any(0 in g and second in g for g in groups))
                            self.assertTrue(all(min(parts[i].bounds[2][0] for i in g) <= .001 for g in groups))
                        else:
                            self.assertEqual(len(groups),1)
                        for i,j in pairs:
                            self.assertLessEqual(separation(parts[i],parts[j],.001),.001,(i,j))
        finally:
            mesh.faces.clear()
            mesh.palette[:] = palette
