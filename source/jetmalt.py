"""Jetmalt. Chrome strip diner."""
title="Jetmalt   /   Diner"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("2c2439 593142 a12b44 dc4143 ff8963 fff1c9 2b556a 438899 60ccbd a5ffe0 97aaba d8e2e5".split())
category="structure"
theme=["modern","urban"]


def sill():
    box(0,0,.441,3,.307,.882,19)
    for j in range(4):
        box(0,-.159,.119+j*.166,3,.069,.051,26)
    box(0,0,.868,3,.42,.113,27)
    box(0,0,2.898,3,.322,.204,26)
    for s in [-1,1]:
        box(1.449*s,0,1.861,.098,.294,1.961,27)


def bay():
    sill()
    box(0,0,1.853,2.851,.105,1.912,22)
    for x in [-.68,.68]:
        box(x,-.069,1.854,.064,.146,1.91,26)
    box(0,-.059,2.399,2.833,.141,.079,27)
    for i in range(3):
        x=(i-1)*.926
        rod((x-.164,-.069,1.575),(x+.163,-.069,2.138),.058,23)


def corner():
    for i in range(8):
        a,b=i*pi/16,(i+1)*pi/16
        for z,h,r,c in [(0,.896,1.634,19),(.886,1.907,1.535,22),(.816,.123,1.72,27),(2.779,.221,1.684,26),(.0935,.051,1.696,26),(.2595,.051,1.696,26),(.4255,.051,1.696,26),(.5915,.051,1.696,26)]:
            loft([[(d*cos(t),-d*sin(t),u) for d,t in [(r,a),(r-.134,a),(r-.134,b),(r,b)]] for u in [z,z+h]],c)
        if i%2==0:
            pot(1.52*cos(a),-1.52*sin(a),.898,[(0,.058),(1.949,.059)],27,7)


def entry():
    for s in [-1,1]:
        box(1.153*s,0,1.363,.694,.302,2.726,22)
        for x in [.809,1.446]:
            box(x*s,0,1.393,.103,.371,2.786,27)
        box(1.143*s,-.191,.719,.669,.113,.091,26)
        box(1.143*s,-.191,2.145,.669,.113,.091,26)
    box(0,0,2.844,3,.456,.312,19)
    box(0,-.227,2.692,1.672,.702,.135,27)
    for j in range(5):
        box((j-2)*.218,-.244,2.858,.131,.041,.096,21)


def hatch():
    sill()
    box(0,-.174,1.006,2.916,.926,.163,26)
    for i in range(6):
        box(0,-.092,2.069+i*.13,2.804,.213,.122,24 if i%2 else 23)
    box(0,0,2.732,2.795,.241,.168,22)
    for s in [-1,1]:
        rod((1.136*s,-.108,.348),(1.136*s,-.561,.953),.064,27)

def cup():
    for s in [-1,1]:
        box(.467*s,0,.326,.078,.136,.652,26)
    rod((0,.098,1.278),(0,-.088,1.278),1.103,18,24)
    rod((0,-.086,1.278),(0,-.132,1.278),1.015,25,24)
    rod((0,-.128,1.278),(0,-.151,1.278),.943,16,24)
    for j in range(8):
        def loop(i):
            return (.337+.269*sin(i*pi/8),-.196,1.161+.244*cos(i*pi/8))
        rod(loop(j),loop(j+1),.054,21,6)
    loft([[(-.539,y,1.452),(.382,y,1.452),(.233,y,.836),(-.391,y,.836)] for y in [-.256,-.133]],19)
    box(-.068,-.259,1.423,.956,.045,.084,21)
    box(-.055,-.171,.744,1.132,.091,.076,24)
    for i in range(3):
        x=(i-1)*.224-.089
        rod((x,-.188,1.556),(x+.097,-.188,1.742),.047,21,6)
        rod((x+.097,-.188,1.742),(x,-.188,1.931),.047,21,6)


def fascia():
    box(0,0,.201,2.998,.985,.4,24)
    for z in [.0385,.3635]:
        box(0,0,z,3,1.059,.077,27)
    box(0,-.501,.189,3,.084,.062,25)


items={
    bay:("Chrome window","diner bay",(2.998,3,.321),(-3,0,0,0)),
    corner:("Curving glass","round corner",None,(4.5,1.5,0,0)),
    entry:("Open vestibule","door surround",None,(0,0,0,0)),
    cup:("Coffee roundel","neon cup",None,(0,0,3.402,0)),
    hatch:("Takeout shutter","service hatch",(2.996,2.996,.396),(3,0,0,0)),
    fascia:("Mint band","roof edge",None,[(x,0,3,0) for x in [-3,0,3]]),
}
proxies={"entry":[proxy(1.124*s,1.338,0,.751,2.676,.36) for s in [-1,1]]+[proxy(0,2.821,0,2.998,.344,.484)],
         "corner":[proxy(1.5*cos((j+.5)*pi/8),1.5,1.5*sin((j+.5)*pi/8),.217+.511*sin((j+.5)*pi/8),3,.217+.511*cos((j+.5)*pi/8)) for j in range(4)]}
route=[(0,2.612),(0,-1.931)]
