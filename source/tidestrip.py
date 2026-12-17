"""Tidestrip. Tidal mosaic and sand access."""
title="Tidestrip   /   Surf district"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("172d44 355673 6988a3 98bfcb bce4de fff3d9 ebbb80 d58a57 984848 f05642 ffae32 176379 139d99 5cdac4".split())
category="structure"
theme=["modern","urban"]


def walk():
    box(0,0,.136,3,3,.272,18)
    for j in range(24):
        x=(j-11.5)*.125
        y=.375*sin(2*pi*x/3)
        for a,b,c in [(-1.5,y-.34,21),(y-.34,y-.16,29),(y-.16,y+.16,27),(y+.16,y+.34,28),(y+.34,1.5,21)]:
            box(x,(a+b)/2,.286,.125,b-a,.028,c)


def wall():
    box(0,0,.24,3,.4,.48,17)
    box(0,0,.55,3,.462,.14,21)
    for s in [-1,1]:
        box(0,s*.201,.341,3,.011,.081,28)
    for x in [-1,0,1]:
        box(x,0,.872,.082,.082,.504,16)
    rod((-1.5,0,1.122),(1.5,0,1.122),.066,16,8)


def bay():
    for j in range(12):
        y=j*.125-.6875
        w=min(3,3.94-2*y)
        box(0,y,.136,w,.125,.272,17)
        box(0,y,.286,w,.125,.028,22+j%2)
    path=[(-1.43,-.70),(-1.43,.424),(-1.105,.68),(0,.68),(1.105,.68),(1.43,.424),(1.43,-.70)]
    for x,y in path:box(x,y,.84,.073,.072,1.08,16)
    for z in [.78,1.367]:
        for a,b in zip(path,path[1:]):rod((*a,z),(*b,z),.058,27,8)


def ramp():
    for j in range(15):
        h=(j+1)*.02
        box(0,(j-7)*.2,h/2,2,.2,h,22+j%2)
        for x in [-.922,.922]:box(x,(j-7)*.2,h+.036,.119,.2,.072,21)


def rinse():
    box(0,0,.052,.887,1.208,.104,19)
    for j in range(9):box((j-4)*.082,-.167,.107,.045,.753,.006,16)
    pot(0,.427,.104,[(0,.168),(.091,.168),(.168,.1),(1.178,.1)],28,10)
    for z in [.579,1.19]:
        rod((0,.427,z),(0,.065,z),.045,18,8)
        pot(0,.065,z-.094,[(0,.088),(.094,.038)],17,8)
        pot(0,.427,z+.038,[(0,.054),(.076,.059)],25,8)


def seat():
    for x in [-.746,.746]:
        box(x,0,.195,.137,.56,.39,17)
        rod((x,.18,.282),(x,.356,.942),.068,17)
    for j in range(4):
        box(0,(j-1.5)*.146,.424,2.026,.133,.068,23)
    for j in range(3):
        box(0,.214+j*.037,.56+j*.14,2.027,.067,.121,28+j%2)


items={
    walk:("Tidal pavement","wave mosaic",(3,.3,3),[(x,0,0,0) for x in [-3,0,3]]),
    wall:("Sea wall","cap rail",(3,1.123,.405),[(x,1.736,0,0) for x in [-3,3]]),
    bay:("Viewing bay","clipped corners",None,(0,2.25,0,0)),
    ramp:("Sand approach","slatted incline",None,(0,-3,0,0)),
    rinse:("Foot rinse","two spouts",None,(-3.77,-.762,.3,0)),
    seat:("Wave bench","slatted back",None,(2.713,1.014,.3,0)),
}
proxies={
    "bay":[proxy(0,.15,0,3,.3,1.5),proxy(0,.84,-.665,2.386,1.08,.123)]+[proxy(x,.84,.085,.144,1.08,1.322) for x in [-1.397,1.397]],
    "ramp":[proxy(0,(j+1)*.01,(7-j)*.2,2,(j+1)*.02,.2) for j in range(15)],
    "rinse":[proxy(0,.052,0,.887,.104,1.208),proxy(0,.75,-.32,.235,1.292,.428)],
    "seat":[proxy(0,.228,0,2,.456,.566),proxy(0,.694,-.274,2,.476,.146)]
}
route=[(0,4.8),(0,-2.36)]
route_height=1.221
