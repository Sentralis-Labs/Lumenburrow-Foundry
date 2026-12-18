import unittest

from quality.poses import compare_pose
from quality.visual import open_image
from tools.inventory import read


class Poses(unittest.TestCase):
    def test_baseline_and_order(self):
        row = read("catalog/burrowfolk.json")["burrowfolk.baker"]
        img = open_image(row["file"])
        compare_pose(row,row,img,img,[16,30])
        for change in (dict(anchor=[16,29]),dict(region=[32,0,32,32]),dict(animation={"frames":2})):
            self.assertRaises(ValueError,compare_pose,dict(row,**change),row,img,img,[16,30])
        shifted = img.copy()
        shifted.paste(img,(1,0))
        self.assertRaises(ValueError,compare_pose,row,row,shifted,img,[16,30])

    def test_playback(self):
        from PIL import Image
        from quality.poses import compare_sequence
        sheet = Image.new("RGBA",(8,2))
        for i in range(4):
            sheet.paste((i*40,128,200,255),(i*2,0,i*2+2,2))
        spec = dict(fps=8,frames=4,frame_size=[2,2],loop=True)
        row = dict(anchor=[1,2],region=[0,0,8,2],dimensions_px=[8,2],animation=spec)
        self.assertEqual(compare_sequence(row,row,sheet,sheet),4)
        legacy = dict(row,animation=dict(fps=8,frames=4,loop=True),frame_px=[2,2])
        self.assertEqual(compare_sequence(legacy,legacy,sheet,sheet),4)
        self.assertRaises(ValueError,compare_sequence,dict(legacy,frame_px=[4,2]),legacy,sheet,sheet)
        conflict = dict(row,frame_px=[4,2])
        self.assertRaises(ValueError,compare_sequence,conflict,conflict,sheet,sheet)
        swapped = sheet.copy()
        swapped.paste(sheet.crop((2,0,4,2)),(4,0))
        swapped.paste(sheet.crop((4,0,6,2)),(2,0))
        self.assertRaises(ValueError,compare_sequence,row,row,swapped,sheet)
        for change in (dict(loop=False),dict(fps=2),dict(frames=3)):
            wrong = dict(row,animation=dict(spec,**change))
            self.assertRaises(ValueError,compare_sequence,wrong,row,sheet,sheet)
