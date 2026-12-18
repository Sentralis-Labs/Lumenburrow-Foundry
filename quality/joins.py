"""Meter-space connectors for declared, axis-aligned fixtures only."""
from math import dist, isfinite


def connectors(r):
    low, high = r["bounds_m"]
    points = r["sockets_m"]
    return bool(points) and all(
        name and len(p)==3 and all(isfinite(x) and a-.001 <= x <= b+.001
                                    for a,x,b in zip(low,p,high))
        for name,p in points.items())


def road_join(a, b, offset, tolerance=.001):
    """A to B along +Z, with continuous box tops and equal clear widths."""
    def slab(r):
        box, = r["collision_boxes_m"]
        x,y,z = box["center"]
        w,h,d = box["size"]
        if min(w,h,d)<=0:
            raise ValueError("Invalid slab")
        return (x-w/2,y+h/2,z-d/2),(x+w/2,y+h/2,z+d/2)
    left, right = slab(a)
    start, end = slab(b)
    return (dist((left[0],left[1],right[2]),tuple(x+d for x,d in zip(start,offset))) <= tolerance
            and abs(right[0]-end[0]-offset[0])<=tolerance)


def barrier_join(a,b):
    if not connectors(a) or not connectors(b):
        return False
    shift = [x-y for x,y in zip(a["sockets_m"]["right"],b["sockets_m"]["left"])]
    first, = a["collision_boxes_m"]
    second, = b["collision_boxes_m"]
    right = first["center"][0]+first["size"][0]/2
    left = second["center"][0]-second["size"][0]/2+shift[0]
    return (dist(shift,[2,0,0])<.001 and abs(right-left)<.001 and
            abs(a["bounds_m"][1][0]-b["bounds_m"][0][0]-shift[0])<.001 and
            all(abs(p["center"][1]-p["size"][1]/2)<.001 for p in (first,second)))
