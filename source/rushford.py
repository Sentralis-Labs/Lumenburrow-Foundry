"""Rushford. Silt path and split plank crossing."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,tau
category="structure"
theme=["rural","river"]
title="Rushford   /   River footpath"
palette.extend("51413b 695246 88614b a67c56 c69963 dfb477 687545 94a359 a6b462 437479 5fa39a 9fd6b9".split())
sides=(-1,1)


def fork():
    box(0,0,.049,3,3,.098,22)
    box(0,0,.107,3,1.8,.026,20)
    box(0,-1.2,.107,1.8,.6,.026,20)
    for s in sides:
        for j in range(4):
            pot((.287+j*.281)*s,1.121+.102*(j%2),.093,[(0,.123),(.087,.102),(.148,.041)],22+j%3,6)
        for j in range(3):
            x=(.285+j*.422)*s
            pot(x,.14*s+.073*j,.117,[(0,.097),(.009,.075)],19,6)


def curve():
    box(0,0,.049,3,3,.098,22)
    for j in range(8):
        loft([[(1.5-r*cos(a),-1.5+r*sin(a),z) for r,z in
               [(.6,.093),(.6,.12),(2.4,.12),(2.4,.093)]]
             for a in [tau*(j+1)/32,tau*j/32]],19+j%2)
    for j in range(6):
        a=tau*(j+.5)/24
        pot(1.5-1.51*cos(a),-1.5+1.51*sin(a),.116,[(0,.193),(.018,.159)],21,6)


def ford():
    box(0,0,.028,2.4,1.8,.056,25)
    box(0,0,.061,2.4,1.8,.011,26)
    for j in range(5):
        x=(j-2)*.48
        for s in sides:
            box(x,.321*s,.086,.469,.621,.068,17+(j+s)%2)
            box(x+.045*s,.746*s,.067,.233,.032,.012,27)


def reeds():
    box(0,0,.057,2.4,.449,.114,22)
    for j in range(10):
        x=(j-4.5)*.231
        h=.441+.091*(j%4)
        for s in sides:
            rod((x,0,.089),(x+.133*s,.148*s,h),.041,22+j%3,3)
        rod((x,0,.091),(x,0,h+.132),.018,23)
        pot(x,0,h,[(0,.054),(.177,.047)],17,6)


def bridge():
    for j in range(8):
        x=(j-3.5)*.265
        h=.12+j*.058
        box(x,0,h/2,.264,1.8,h,18+j%2)
        for s in sides:
            pot(x,.736*s,h-.006,[(0,.032),(.014,.032)],16,6)
    for s in sides:
        for x,h in [(-.912,.569),(.926,.979)]:
            box(x,.834*s,h/2,.116,.147,h,16)
        rod((-.968,.834*s,.512),(.972,.834*s,.936),.062,17)


def gate():
    for s in sides:
        box(s*.973,0,1.233,.172,.231,2.466,17)
        box(s*.973,0,.236,.279,.296,.472,16)
        rod((s*.972,0,2.151),(s*.547,0,2.403),.079,18)
        rod((0,0,2.789),(s*1.294,0,2.371),.097,19)
    box(0,0,2.779,.192,.193,.201,17)
    box(0,0,2.416,2.496,.237,.162,17)
    box(0,-.126,2.393,.731,.151,.307,20)
    for s in sides:
        rod((-.176,-.218,2.395+.079*s),(.166,-.218,2.396),.033,16)


items={
    curve:("Silt curve","stepping stones",(3,.12,3),(-3,0,0,0)),
    fork:("Dirt junction","grass fork",(3,.12,3),(0,0,0,0)),
    ford:("Stone ford","shallows",None,(2.7,0,0,0)),
    reeds:("Reed bank","cattails",None,[(2.7,1.126*s,0,0) for s in sides]),
    bridge:("Bridge incline","plank approach",None,(4.96,0,0,0)),
    gate:("Way gate","direction board",None,(0,-1.173,.12,0)),
}
proxies={"gate":[proxy(s*.973,1.189,0,.218,2.378,.253) for s in sides]+[proxy(0,2.488,0,1.72,.504,.331)],
         "ford":[proxy(.48*(j-2),.06,0,.48,.12,1.28) for j in range(5)],
         "bridge":[proxy((j-3.5)*.265,(.12+j*.058)/2,0,.265,.12+j*.058,1.8) for j in range(8)]}
route_height=1.046
route=[(0,1.481),(0,-.763)]
