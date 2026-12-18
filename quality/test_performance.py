from unittest import TestCase
from quality.performance import barrel, swept, cost


class Performance(TestCase):
    def test_levels(self):
        a,b,c = [barrel(i) for i in range(3)]
        self.assertEqual((a[2],b[2],c[2]),(364,348,342))
        self.assertTrue(len(a[0])>len(b[0])>len(c[0]))
        self.assertEqual(a[1],c[1])
        self.assertRaises(ValueError,barrel,3)
        self.assertEqual(cost({"file":"a.png","dimensions_px":[32,32]})["rgba_bytes"],4096)

    def test_motion(self):
        blade = [(0,0),(1,0)]
        self.assertTrue(swept(blade,[(.706,.708),(.706,.708)],degrees=(0,90)))
        self.assertFalse(swept(blade,[(1.1,2),(1.2,2)],degrees=(0,105)))
        self.assertTrue(swept(blade,[(-.01,.01),(-1,-.99)],degrees=(360,0)))
        self.assertTrue(swept(blade,[(1.4,1.5),(-.1,.1)],slide=(1,0)))
        self.assertFalse(swept(blade,[(3,4),(0,1)],slide=(1,0)))
        self.assertRaises(ValueError,swept,blade,[(0,1),(0,1)],degrees=(0,400))
