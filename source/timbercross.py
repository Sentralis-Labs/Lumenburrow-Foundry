"""Timbercross. Two-meter wall bays and a four-meter pitched span."""
from source.mesh import box, rod, loft
from source.collision import box as proxy

title = "Timbercross   /   Village house"
sides = (-1,1)


def frame():
    for i in sides:
        box(.925*i,0,1.25,.15,.18,2.5,1)
        box(.925*i,0,.14,.15,.20,.28,6)
    box(0,0,2.41,1.70,.18,.18,1)


def wall():
    frame()
    box(0,0,1.21,1.70,.115,2.26,8)
    box(0,0,.1,1.70,.16,.2,6)
    box(0,0,.75,1.72,.17,.14,2)
    for i in sides:
        rod((i*.78,0,.80),(i*.04,0,2.35),.12,1)
    box(0,0,1.55,.13,.18,1.52,2)


def doorway():
    frame()
    for i in sides:
        box(i*.79,0,1.16,.12,.13,2.32,8)
        box(i*.67,0,1.06,.14,.215,2.12,2)
        box(i*.67,0,.15,.18,.25,.3,6)
        box(i*.67,0,2.05,.24,.28,.12,3)
        rod((i*.67,-.13,2.05),(i*.67,-.16,2.05),.045,15,6)
    box(0,0,2.22,1.7,.23,.20,2)
    box(0,0,2.22,.23,.28,.22,3)


def window():
    frame()
    box(0,0,.475,1.7,.12,.95,8)
    box(0,0,.1,1.7,.17,.2,6)
    box(0,0,2.17,1.7,.12,.30,8)
    for i in sides:
        box(i*.74,0,1.485,.22,.12,1.07,8)
        box(i*.61,0,1.49,.10,.17,1.19,1)
        box(i*.3,0,1.48,.53,.06,1.02,11)
        box(i*.30,0,1.80,.53,.08,.34,12)
        box(i*.45,0,.78,.11,.31,.22,1)
    box(0,0,1.51,.075,.18,1.11,3)
    box(0,0,1.61,1.17,.14,.07,3)
    box(0,0,2.02,1.4,.20,.12,2)
    box(0,-.03,.95,1.48,.32,.12,2)


def floor():
    box(0,0,.036,2,2,.062,0)
    for i in range(8):
        box((i-3.5)*.25,0,.06,.248,2,.12,2 if i%3 else 3)
        for j in sides:
            box((i-3.5)*.25,j*.88,.119,.028,.028,.002,5)


def gable():
    # Triangular prism with outward normals. Base spans two neighboring bays.
    loft([[(-2,y,0),(2,y,0),(0,y,1)] for y in (.06,-.06)],8)
    box(0,0,.065,4,.19,.13,1)
    for i in sides:
        rod((i*1.94,0,.08),(0,0,.99),.11,1)
        box(i*.85,0,.28,.12,.18,.56,2)
    box(0,0,.51,.15,.21,1,1)


def roof():
    box(.962,0,1.075,.076,2,.084,2)
    for j in range(5):
        a,b = j*.4-1,(j+1)*.4-1
        for k in range(4):
            y = -1+k*.5
            loft([[(x,t,(x+1)*.5+offset) for x,t in
                   [(a,y),(b,y),(b,y+.5),(a,y+.5)]]
                  for offset in (0,.09)],9 if (j+k)%3 else 1)
        box(a+.022,0,(a+1)*.5+.097,.044,2,.04,2)


# Positions are in the Blender ground plane. Height precedes yaw.
items = {
    wall: ("Braced plaster wall","wall plaster bracing",(2,2.50,.18),
           [(-1,2,.12,180),(2,1,.12,90),(-2,-1,.12,-90)]),
    window: ("Mullioned casement","window glass sill",(2,2.50,.18),
             [(1,-2,.12,0),(1,2,.12,180),(2,-1,.12,90),(-2,1,.12,-90)]),
    doorway: ("Open lintel bay","door gate entry",None,[(-1,-2,.12,0)]),
    floor: ("Pegged oak floor","floor planks interior",(2,.12,2),
            [(x,y,0,0) for x in sides for y in sides]),
    gable: ("Half timber gable","gable attic truss",None,[(0,i*2,2.62,0) for i in sides]),
    roof: ("Clay roof pitch","roof tile slope",None,[(i,j,2.62,0 if i<0 else 180) for i in sides for j in sides]),
}
proxies = {"doorway":[proxy(i*.80,1.06,0,.4,2.12,.20) for i in sides]+[proxy(0,2.31,0,2,.38,.20)]}
route_height = 1.03
route = [(-1,3.2),(-1,0)]
