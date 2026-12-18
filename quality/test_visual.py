import tempfile
from pathlib import Path
import unittest
from PIL import Image, ImageDraw
from quality.visual import inspect, frame_issues, region_matches, regression, seams


class Visual(unittest.TestCase):
    def setUp(self):
        self.icon = Image.new("RGBA", (32,32))
        pen = ImageDraw.Draw(self.icon)
        pen.rectangle((6,8,23,19), "orange")
        pen.rectangle((8,20,13,25), "brown")

    def test_framing(self):
        self.assertFalse(inspect(self.icon)["issue"])
        for bad in (Image.new("RGBA",(32,32)), Image.new("RGBA",(32,32),"white"),
                    self.icon.crop((7,0,31,32))):
            self.assertTrue(inspect(bad)["issue"])
        solid = Image.new("RGBA", (32,32))
        solid.paste("orange",(5,6,20,22))
        self.assertFalse(inspect(solid, monochrome=True)["issue"])
        self.assertTrue(inspect(solid)["issue"])

    def test_cast_shadow(self):
        ground = Image.new("RGBA",(32,32),(185,172,158,255))
        ground.paste(self.icon,mask=self.icon)
        ground.paste((65,62,65,255),(23,16,32,18))
        self.assertIn("boundary", inspect(ground)["issue"])
        self.assertFalse(inspect(ground,sand_floor=True)["issue"])
        ground.paste("red",(22,16,32,18))
        self.assertIn("boundary",inspect(ground,sand_floor=True)["issue"])

    def test_regression(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)/"diff.png"
            altered = self.icon.copy()
            altered.putpixel((10,12),(254,165,0,255))
            self.assertFalse(regression(self.icon, altered, out)["issue"])
            altered.paste((0,0,0,0),(8,20,14,26))
            self.assertTrue(regression(self.icon, altered, out)["issue"])
            self.assertTrue(out.exists())

    def test_atlas(self):
        sheet = Image.new("RGBA", (64,32))
        sheet.paste(self.icon)
        self.assertTrue(region_matches(self.icon,sheet,(0,0,32,32)))
        for x in (1,33,-1):
            self.assertFalse(region_matches(self.icon,sheet,(x,0,32,32)))
        spec = dict(frame_px=[32,32], animation=dict(frames=2))
        self.assertTrue(frame_issues(sheet, spec))
        self.assertFalse(frame_issues(sheet, dict(spec, empty_frames=[1])))
        self.assertTrue(frame_issues(self.icon, spec))
        sheet.paste(self.icon, (32,0))
        self.assertFalse(frame_issues(sheet, {"animation":{"frames":2,"frame_size":[32,32]}}))
        self.assertTrue(frame_issues(self.icon, dict(palette_rgba=[[1,1,1,255]])))
        edges = {}
        self.assertTrue(seams(self.icon, "", edges))
        self.icon.putpixel((0,9),(255,255,255,255))
        self.assertFalse(seams(self.icon, "", edges))

    def test_review_never_transfers_to_changed_art(self):
        from quality.visual import reviewed_shadow
        key = "bowhollow.clamps"
        path = Path("previews/bowhollow/clamps.png")
        issue = {"issue":"boundary"}
        self.assertTrue(reviewed_shadow(key,path,issue))
        self.assertFalse(reviewed_shadow("unknown",path,issue))
        self.assertFalse(reviewed_shadow(key,path,{"issue":"boundary, lighting"}))
        with tempfile.TemporaryDirectory() as tmp:
            cropped = Path(tmp)/"changed.png"
            self.icon.crop((7,0,31,32)).save(cropped)
            self.assertFalse(reviewed_shadow(key,cropped,issue))
