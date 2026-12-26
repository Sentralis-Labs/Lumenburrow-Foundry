from unittest import TestCase
from unittest.mock import patch
from PIL import Image

from quality.tiles import FREE, labels, verify


class Tiles(TestCase):
    def test_contracts(self):
        cells = [(str(i),dict(anchor=[16,16], region=[i*32,0,32,32], file=str(i))) for i in range(16)]
        images = {str(i):Image.new("RGBA",(32,32),"orange") for i in range(16)}
        with patch("quality.tiles.open_image",side_effect=images.__getitem__):
            for pack, expected in [("peatwalk",256),("shellbay",128),("russetrow",178),
                                   ("loomfloor",196),*((name,512) for name in sorted(FREE))]:
                count, checks = verify(pack,cells)
                self.assertEqual(count,expected)
                self.assertFalse(any(c["mismatches"] for c in checks.values()))
            images["3"].putpixel((0,15),(0,0,0,0))
            for pack in FREE:
                self.assertTrue(verify(pack,cells)[1]["3"]["mismatches"])
            self.assertTrue(verify("peatwalk",cells)[1]["3"]["mismatches"])
            self.assertRaises(ValueError,verify,"peatwalk",cells[:-1])
            cells[0][1]["anchor"][0] += 1
            self.assertRaises(ValueError,verify,"peatwalk",cells)
        self.assertRaises(ValueError,labels,"missing",0,{})
