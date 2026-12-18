from unittest import TestCase
from quality.alignment import handcart, positions
from tools.inventory import read


class Alignment(TestCase):
    def test_handcart(self):
        points = positions(read("catalog/assets.json")["cinderfair.handcart"])
        self.assertTrue(handcart(points))
        for side in (-1,1):
            self.assertFalse(handcart([(x,y,z) for x,y,z in points if x*side<=.56]))
            self.assertFalse(handcart([(x,y+.01 if x*side>.73 else y,z) for x,y,z in points]))
            self.assertFalse(handcart([(x,y,z+.02 if .56<x*side<.70 else z) for x,y,z in points]))

    def test_engine(self):
        from quality.alignment import engine
        points = positions(read("catalog/bellrun.json")["bellrun.engine"])
        self.assertTrue(engine(points))
        for side in (-1,1):
            for center in (3.137,-1.678,-3.187):
                def near(x,z):
                    return side*x>1.25 and abs(z-center)<.65
                self.assertFalse(engine([(x,y,z) for x,y,z in points if not near(x,z)]))
                self.assertFalse(engine([(x,y+.01 if near(x,z) else y,z) for x,y,z in points]))

    def test_static_actor(self):
        from quality.alignment import static_actor
        row = read("catalog/claykin.json")["claykin.watch"]
        self.assertTrue(static_actor(row))
        self.assertFalse(static_actor(dict(row,rig="custom")))
        for change in (dict(skins=[{}]),dict(animations=[{}]),dict(nodes=[{"skin":0}]),
                       dict(meshes=[{"primitives":[{"attributes":{"JOINTS_0":0}}]}])):
            self.assertFalse(static_actor(row,dict({"nodes":[{}],"meshes":[]},**change)))
