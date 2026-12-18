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
