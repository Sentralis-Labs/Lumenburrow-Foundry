from unittest import TestCase
from quality.joins import connectors, road_join, barrier_join
from tools.inventory import read


class Assembly(TestCase):
    def test_road(self):
        rows = read("catalog/dunetrace.json")
        a,b = rows["dunetrace.stones"],rows["dunetrace.track"]
        self.assertTrue(road_join(a,b,[0,0,3]))
        for bad in ([0,.02,3],[.1,0,3],[0,0,3.1]):
            self.assertFalse(road_join(a,b,bad))

    def test_barrier(self):
        a = read("catalog/wayside.json")["wayside.hitching-rail"]
        b = read("catalog/assets.json")["cinderfair.fence"]
        self.assertTrue(barrier_join(a,b))
        b["collision_boxes_m"][0]["size"][0] -= .1
        self.assertFalse(barrier_join(a,b))
        a["sockets_m"]["right"][0] = 3
        self.assertFalse(connectors(a))
        self.assertFalse(barrier_join(a,b))
