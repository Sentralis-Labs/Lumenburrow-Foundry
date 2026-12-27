from math import sin, cos, tau
from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("2c2026 49302a 62392a 925633 b57641 e5a35e 3e4828 53693e 7a9951 9dae60 27736a 74937e".split())
theme = ["forest","woodland","habitat"]
category = "structure"


title = "Windfall Barriers and Hanging Limbs"


def base(x,y,r,h):
    pot(x,y,0,[(0,r*1.388),(.237,r),(h,r*.827)],17,8)
    pot(x,y,h-.02,[(0,r*.763),(.041,r*.71)],21,8)


def limb(a,b,r):
    rod(a,b,r,18,7)
    c=tuple(y+(y-x)*.031 for x,y in zip(a,b))
    rod(b,c,r*.772,20,7)


def cross():
    for s in (-1,1):
        base(s*.913,0,.27,.541)
        limb((s*1.133,s*.111,.391),(-s*1.247,s*.111,1.492),.233)
        limb((-s*.531,s*.123,1.139),(-s*.681,s*.633,1.472),.09)
    for i in (-1,0,1):
        rod((i*.185,-.217,1.007),(i*.185,.252,1.021),.052,23,5)


def hung():
    base(-.864,0,.302,2.43)
    limb((-.881,0,1.741),(-.34,.057,2.404),.157)
    limb((-.743,.061,2.179),(1.104,.122,.562),.206)
    limb((.721,.119,.901),(1.123,-.389,.415),.106)
    for i in range(4):
        x=.438+.209*i
        z=1.102-i*.181
        rod((x,.122,z),(x+.11,.068,z-.261),.031,23,6)
        pot(x+.107,.068,z-.422,[(0,.11),(.212,.288),(.386,.121)],23+i%3,7)


def fan():
    base(0,0,.416,.556)
    for i in range(7):
        a=tau*i/7
        x,y=1.146*cos(a),1.146*sin(a)
        z=.612+i%3*.417
        limb((0,0,.348),(x,y,z),.147)
        rod((x*.74,y*.74,.348+(z-.348)*.74),(x*.831,y*.831,z+.44),.074,19,5)


def shear():
    base(-.681,0,.402,1.122)
    limb((-.714,0,.825),(1.167,0,.308),.286)
    for i in range(6):
        a=tau*i/6
        x,y=.233*cos(a),.233*sin(a)
        rod((x-.681,y,1.011),(x*1.29-.681,y*1.11,1.325+i*.069),.092,20+i%2,5)
    limb((.521,0,.486),(.821,-.559,.738),.118)


def jam():
    for x in (-.952,.952):
        base(x,0,.238,1.311)
    for i in range(6):
        s=1-2*(i%2)
        z=.219+i*.189
        limb((-1.153,.253*s,z),(1.163,-.249*s,z+.132),.152)
    for x in (-.582,.431):
        limb((x,.594,.169),(x,-.517,1.413),.109)


def comb():
    base(-.882,0,.29,.691)
    base(.863,.042,.31,.481)
    limb((-1.239,0,.541),(1.232,0,.353),.217)
    for i in range(6):
        x=(i-2.5)*.362
        y=.379*(-1)**i
        limb((x,0,.457),(x+.21,y,1.261+.241*(i%3)),.083)
        rod((x+.14,y*.612,1.035),(x-.167,y,1.271),.049,19)


def canopy():
    base(0,0,.32,.827)
    for i in range(5):
        a=tau*i/5
        x,y=.731*cos(a),.731*sin(a)
        z=.629+.141*(i%3)
        limb((0,0,.587),(x,y,z),.166)
        pot(x,y,z-.286,[(0,.246),(.242,.493),(.579,.367),(.784,.119)],22+i%4,7)
    limb((0,0,.599),(-.119,.096,1.833),.137)


def pinned():
    pot(-.76,0,0,[(0,.561),(.416,.609),(.912,.31)],6,7)
    pot(.831,.028,0,[(0,.459),(.262,.516),(.721,.231)],7,7)
    limb((-1.14,-.273,.986),(1.178,-.208,.647),.207)
    for i in range(4):
        x=(i-1.5)*.311
        rod((x,-.232,.841),(x*.814,-.412,.094),.069,22+i%2,6)



items = {
    cross: ("Crossed crown snag","barrier",(2.22,1.58,0.86),(-4.5,2.89,0,0)),
    hung: ("Suspended leafy bough","branch",(2.21,2.33,0.72),(-1.5,2.89,0,0)),
    fan: ("Radial deadfall knot","tangle",(1.87,1.56,1.95),(1.5,2.89,0,0)),
    shear: ("Sheared trunk hinge","splinter",(2.07,1.39,0.96),(4.5,2.89,0,0)),
    jam: ("Storm timber jam","pile",(2.33,1.44,0.93),(-4.5,-2.89,0,0)),
    comb: ("Snapped limb comb","snag",(2.31,1.46,0.92),(-1.5,-2.89,0,0)),
    canopy: ("Fallen leaf canopy","crown",(2.06,1.69,2.06),(1.5,-2.89,0,0)),
    pinned: ("Rock pinned trunk","stone",(2.44,1.12,1.08),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
