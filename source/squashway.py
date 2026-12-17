"""Squashway. Marked indoor court."""
title="Squashway   /   Racquet hall"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("17253b 34445d 648099 9fb5c7 c9d9dd f2f2df d93738 962e46 207884 4ebbb0 88d9c3 c58654 e4af74 f6ce94 ffbe38".split())
category="structure"
theme=["modern","urban"]


def floor():
    box(0,0,.066,6.4,9.75,.132,17)
    for j in range(32):
        box((j-15.5)*.2,0,.152,.2,9.75,.04,28+(j//3+j)%2)
    box(0,-.615,.174,6.4,.05,.004,22)
    box(0,-2.7575,.174,.05,4.235,.004,22)
    for s in [-1,1]:
        box(s*1.625,-1.415,.174,.05,1.55,.004,22)
        box(s*2.4,-2.19,.174,1.6,.05,.004,22)


def front():
    for x in [-3.277,3.277]:box(x,0,2.3835,.154,.154,4.767,18)
    box(0,0,2.36,6.4,.154,4.72,21)
    for z in [.652,1.952,4.742]:box(0,-.068,z,6.4,.051,.05,22)
    box(0,-.086,.386,6.4,.059,.481,19)
    for j in range(15):box((j-7)*.426,-.119,.39,.01,.01,.427,18)


def side():
    loft([[(x,y,z) for y,z in [(-4.875,0),(4.875,0),(4.875,4.767),(-4.875,2.327)]]
          for x in [-.077,.077]],21)
    loft([[(x,y,z) for y,z in [(-4.875,2.277),(4.875,4.717),(4.875,4.767),(-4.875,2.327)]]
          for x in [-.086,.086]],22)
    for x in [-.078,.078]:box(x,0,.148,.012,9.75,.057,18)


def back():
    for s in [-1,1]:
        box(s*1.862,0,1.147,2.676,.133,2.294,20)
        for x in [.521,1.791,3.168]:
            box(s*x,0,1.143,.058,.158,2.286,17)
    for x in [-3.277,3.277]:box(x,0,1.1635,.154,.154,2.327,18)
    box(0,0,2.302,6.4,.151,.05,22)
    box(0,0,2.239,1.037,.147,.083,17)


def barrier():
    for x in [-1.09,0,1.09]:
        box(x,0,.041,.224,.473,.082,16)
        box(x,0,.605,.048,.047,1.156,18)
    for z in [.32,.786,1.184]:
        rod((-1.201,0,z),(1.201,0,z),.047,24,8)


def perch():
    for x in [-.442,.442]:
        for s in [-1,1]:
            box(x,s*.55,.042,.128,.169,.084,16)
            rod((x,s*.55,.067),(x,s*.314,1.731),.051,18,6)
        box(x,.019,1.768,.084,.877,.318,17)
    for j in range(6):
        box(0,-.54+j*.042,.204+j*.248,.941,.104,.069,18)
    box(0,0,1.578,1.007,.731,.121,24)
    box(0,.334,1.861,.899,.081,.66,25)
    box(0,-.367,1.927,1.047,.341,.072,16)


items={
    floor:("Squash floor","service boxes",(6.4,.176,9.75),(0,0,0,0)),
    front:("Tin wall","service line",(6.4,4.745,.154),(0,4.952,0,0)),
    side:("Side panel","raked line",None,[(x,0,0,0) for x in [-3.277,3.277]]),
    back:("Rear entry","open doorway",None,(0,-4.952,0,0)),
    barrier:("Spectator rail","twin bars",(2.336,1.179,.08),[(-1.79,-6.009,0,0),(1.79,-6.009,0,0)]),
    perch:("Marker chair","ladder seat",(.938,1.774,.898),(-4.172,-4.737,0,0)),
}
proxies={
    "back":[proxy(x,1.146,0,2.685,2.292,.151) for x in [-1.86,1.86]]+[proxy(0,2.259,0,1.039,.127,.148)],
    "side":[proxy(0,1.164+j*.305,(-j+1.5)*2.4375,.158,2.328+j*.61,2.4375) for j in range(4)],
}
route=[(0,6.7),(0,-4.27)]
route_height=1.092
