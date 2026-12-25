from math import nan
from unittest import TestCase
from source import mesh
from quality.geometry import audit, capture, Part


def cube(name, x=0, width=1):
    def build():
        mesh.box(x,0,.5,width,1,1,0)
    part, = capture(build)
    mesh.faces.clear()
    part.name = name
    return part


class Geometry(TestCase):
    def test_defective_cube(self):
        faces = cube("body").faces
        self.assertFalse(Part("body", faces).defects)
        self.assertIn("duplicate face", Part("body", faces+faces[:1]).defects)
        self.assertIn("inward face or concavity", Part("back", [faces[0][::-1]]+faces[1:]).defects)
        self.assertIn("zero area", Part("body", faces+[[faces[0][0]]*3]).defects)
        self.assertRaises(ValueError, Part, "broken", faces+[[(nan,0,0)]*3])
        self.assertRaises(ValueError, Part, "flat", faces[:1])
        self.assertIn("short edge", cube("thin",width=.000009).defects)

    def test_floating_parts_and_limits(self):
        for gap, bad in [(.00499,False),(.005,False),(.00501,True),(.05,True)]:
            parts = [cube("axle"),cube("wheel",1+gap)]
            self.assertEqual(bool(audit(parts,"axle",[("wheel","axle",.005)])),bad)
        self.assertTrue(audit([cube("seat"),cube("leg",1.05)],"seat"))
        self.assertFalse(audit([cube("base"),cube("crystal",2)],"base",independent=["crystal"]))
        chain = [cube("roof"),cube("chain",1),cube("lamp",2)]
        self.assertFalse(audit(chain,"roof"))
        self.assertTrue(audit(chain,"roof",[("lamp","roof",.005)]))

    def test_diagonal_separation(self):
        def beam():
            mesh.rod((0,0,.1),(1,1,.1),.03,1)
        rod, = capture(beam)
        mesh.faces.clear()
        def peg():
            mesh.box(.1,.8,.1,.1,.1,.2,0)
        peg_part, = capture(peg)
        mesh.faces.clear()
        peg_part.name = "peg"
        self.assertTrue(audit([rod,peg_part],rod.name))

    def test_invalid_contact_declaration(self):
        self.assertRaises(ValueError, audit, [cube("root")], "root", tolerance=nan)
        self.assertRaises(ValueError, audit, [cube("root")], "root", independent=["typo"])

    def test_oakrest_stud_seats_in_top_rail(self):
        from source.oakrest import chair
        from quality.geometry import separation
        self.addCleanup(mesh.faces.clear)
        parts = capture(chair)
        rail, stud = parts[9], parts[-1]
        self.assertAlmostEqual(rail.bounds[1][0], .170)
        self.assertAlmostEqual(stud.bounds[1][0], .130)
        self.assertLessEqual(separation(rail, stud, .005), -.0099)
        self.assertEqual(audit(parts, parts[0].name), [])
        # Reconstruct the original detached end without changing the recipe.
        old = Part("old", [[(x,.16 if y>.17 else y,z) for x,y,z in face]
                           for face in stud.faces])
        self.assertAlmostEqual(separation(rail,old,.005), .01)
        self.assertTrue(audit(parts[:-1]+[old], parts[0].name))

    def test_named_contacts(self):
        from source import market
        from quality.geometry import CONTRACTS, contact_report
        self.addCleanup(mesh.faces.clear)
        for slug in CONTRACTS:
            with self.subTest(slug=slug):
                parts = capture(getattr(market,slug))
                mesh.faces.clear()
                report = contact_report(slug,parts)
                self.assertEqual(report["advisory"],[])
                self.assertRaises(ValueError,contact_report,slug,parts[:-1])
                name = report["contacts"][0]["target"]
                i = next(i for i,p in enumerate(parts) if p.name==name)
                parts[i] = Part(name,[[(x+4,y,z) for x,y,z in face] for face in parts[i].faces])
                warnings = contact_report(slug,parts)["advisory"]
                self.assertTrue(any(w["issue"]=="detached" and w["target"]==name for w in warnings))

    def test_library_contact_groups(self):
        from quality.trace_library import result
        self.assertRaises(ValueError,result,[])
        chain = [cube("a"),cube("c",2.01),cube("b",1.005)]
        self.assertEqual(result(chain)["groups"],[[0,1,2]])
        split = result(chain+[cube("end",3.016)])
        self.assertEqual(split["groups"],[[0,1,2],[3]])
        self.assertEqual(split["state"],"review")

    def test_library_matches_full_axis_test(self):
        from quality.geometry import separation
        from quality.trace_library import near, LIMIT
        self.addCleanup(mesh.faces.clear)
        def sloping():
            mesh.rod((0,0,.1),(1,1,.1),.03,1)
        beam, = capture(sloping)
        mesh.faces.clear()
        cases = [cube("ref"),beam]+[cube(str(x),x) for x in (.15,.98,1.005,1.0051,2)]
        for a in cases:
            for b in cases:
                self.assertEqual(near(a,b),separation(a,b,LIMIT)<=LIMIT+1e-9)

    def test_direct_faces_interleaved_with_lofts(self):
        self.addCleanup(mesh.faces.clear)
        def make():
            for x in (0,3):
                a,b,c,d = (x,0,0),(x+1,0,0),(x,1,0),(x,0,1)
                mesh.face([a,c,b],1)
                mesh.box(x,0,1.5,.5,.5,1,1)
                mesh.face([a,b,d],1)
                mesh.face([b,c,d],1)
                mesh.face([c,a,d],1)
        make()
        expected = mesh.export("sample")[0]
        parts = capture(make)
        self.assertEqual([len(p.faces) for p in parts],[6,6,4,4])
        self.assertEqual(mesh.export("sample")[0],expected)
        from quality.trace_library import islands
        self.assertEqual(islands(parts),[[0,2],[1,3]])

    def test_previous_support_gaps(self):
        from source import market
        from quality.geometry import contact_report
        self.addCleanup(mesh.faces.clear)
        for name,indices,shift in (("bench",[8],.08),("canopy",[8,19],.035)):
            with self.subTest(name=name):
                parts = capture(getattr(market,name))
                mesh.faces.clear()
                self.assertFalse(contact_report(name,parts)["advisory"])
                for i in indices:
                    faces = [[(x,y,z-shift) for x,y,z in face] for face in parts[i].faces]
                    parts[i] = Part(parts[i].name,faces)
                issues = contact_report(name,parts)["advisory"]
                self.assertTrue(any(v["issue"]=="unsupported" for v in issues))
                self.assertEqual(sum(v["issue"]=="detached" for v in issues),2)


# These are single physical assemblies. Keep separate freestanding props out.
REPAIRED_CONTACTS = """
alderpad.squirrel
beambay.chimney
bunlane.stile
canterpost.block
chalkwick.mapstand
chimehall.stalls
coalrest.bunk
fleecebay.trolley
millbank.coop
nuthearth.grader
oatsway.cart
pinlane.mirror
stackmere.stool
tickmantel.torsion
tideclaw.lobster
tokenloop.capsule
tokenloop.scale
turncall.station
twinegate.cart
updrift.routeboard
vacrow.change
vacrow.scent
vaultdeep.arch
vellumstar.ring
velvetpin.treadle
verdantcourt.ceiling
vesperhall.veil
vigilwax.ledger
violetcut.grader
violetwell.mint
walnutrise.closet
warpcrest.warp
weftwood.loom
wickglass.lens
winterhaul.sled
wrenbrake.sloe
zipwake.tower
""".split()

REPAIRED_SURFACES = """
amberveil.canopy
batchbay.chute
batchbay.conveyor
beamcroft.dormer
beamcroft.run
bladeclub.pole
cloudmedusa.fan
cragkid.shelter
dayward.bed
freshwalk.curb
keywatch.cell
ochrepool.cracked
reednest.hut
roseling.moth
roseling.skate
rushcabin.hatch
sealbench.balance
sealbench.bench
sealbench.witness
siroccourt.arch
spokehill.folder
spokehill.utility
sproutmalt.shovel
stringbright.booth
stringbright.drum
toybriar.rocker
veinfall.rosette
walnutrise.flight
""".split()


class RepairedRecipes(TestCase):
    def test_repaired_parts(self):
        from collections import Counter
        from math import fsum
        from runpy import run_module
        from quality.trace_library import islands

        for key in REPAIRED_CONTACTS + REPAIRED_SURFACES:
            with self.subTest(asset=key):
                pack, slug = key.split(".")
                palette = mesh.palette[:]
                try:
                    module = run_module("source." + pack)
                    pieces = capture(module[slug])
                finally:
                    mesh.faces.clear()
                    mesh.palette[:] = palette
                self.assertTrue(pieces)
                if key in REPAIRED_CONTACTS:
                    self.assertEqual(len(islands(pieces)), 1)
                    continue

                # A hollow or curved piece can be concave with correct winding.
                # Each directed edge must have one opposite on the same shell.
                for part in pieces:
                    edges = Counter()
                    terms = []
                    for face in part.faces:
                        ring = list(map(tuple, face))
                        edges.update(zip(ring, ring[1:] + ring[:1]))
                        a = ring[0]
                        for b, c in zip(ring[1:], ring[2:]):
                            terms.append(sum(x*y for x, y in zip(a, mesh.cross(b, c))))
                    self.assertTrue(all(count == 1 and edges[b, a] == 1
                                        for (a, b), count in edges.items()), part.name)
                    self.assertGreater(fsum(terms), 0, part.name)
