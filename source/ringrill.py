"""Ringrill. Open stone irrigation channels."""
title="Ringrill   /   Palm gardens"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
theme=["desert","rural"]
category="structure"
palette.extend("402333 66312a 974737 b9653b cf8851 e8a963 f4cd85 294a3e 4a693c 6d903e a1b555 1a5d71 21888f 5cbfb1 9e3d47".split())


def date(x,y,z,r,c):
    pot(x,y,z,[(0,r*.54),(.914*r,r),(2.203*r,r*.667)],c,5)

def channel(kind):
    box(0,0,.081,2,2,.162,19)
    for i in range(10):
        for j in range(10):
            u,v=abs(i-4.5),abs(j-4.5)
            wet=(v<2 and (i<=6 or kind!=1)) or (kind!=0 and u<2 and j>=3)
            h=.081 if wet else .2
            box((i-4.5)*.2,(j-4.5)*.2,.162+h/2,.2,.2,h,28 if wet else 20+int(max(u,v)==4.5))


def run():
    channel(0)


def bend():
    channel(1)


def split():
    channel(2)


def lift():
    for y in [-.366,.366]:
        box(0,y,.081,1.653,.236,.162,17)
        box(0,y,1.104,.141,.149,2.177,18)
        for s in [-1,1]:rod((s*.613,y,.137),(0,y,1.191),.064,18)
    rod((0,-.534,2.073),(0,.528,2.073),.103,16,8)
    rod((-1.213,0,1.704),(1.667,0,2.582),.106,19,7)
    pot(-1.107,0,1.531,[(0,.182),(.233,.271),(.403,.144)],6,8)
    rod((1.546,0,2.518),(1.546,0,.916),.024,22,5)
    for y in [-.217,.217]:rod((1.546,0,.938),(1.546,y,.663),.026,21)
    pot(1.546,0,.252,[(0,.166),(.423,.252)],18,10)
    pot(1.546,0,.652,[(0,.251),(.054,.264)],16,10)


def stop():
    for y in [-.549,.549]:
        box(0,y,.544,.118,.116,1.088,17)
        box(0,y,.071,.537,.181,.142,19)
    for j in range(4):box(0,0,.119+j*.128,.112,1.012,.121,18+j%2)
    box(0,0,1.008,.188,1.317,.124,17)
    rod((0,0,.479),(0,0,1.328),.044,6,6)
    rod((0,-.363,1.308),(0,.363,1.308),.047,19,8)


def ring():
    pot(0,0,0,[(0,.946),(.186,.946)],19,16)
    pot(0,0,.181,[(0,.877),(.064,.877)],28,16)
    pot(0,0,.226,[(0,.453),(.117,.453)],18,16)
    for j in range(16):
        a=j*pi/8
        if j not in (11,12,13):
            loft([[(r*cos(t),r*sin(t),z) for r,t in [(.759,a-.196),(.926,a-.196),(.926,a+.196),(.759,a+.196)]]
                  for z in [.168,.362]],20+j%2)
    box(0,-.796,.1215,.8,.408,.243,28)
    for x in [-.491,.491]:box(x,-.81,.181,.182,.38,.356,21)


items={
    run:("Stone runnel","straight channel",(2,.301,2),[(-4,1.632,0,0),(-2,1.632,0,0)]),
    split:("Split basin","branch channel",(2,.301,2),(0,1.632,0,0)),
    bend:("Channel turn","bent stone",(2,.301,2),(2,1.632,0,0)),
    ring:("Palm ring","planting basin",None,[(x,3.632,0,0) for x in (0,2)]),
    stop:("Sluice stop","spindle gate",(.156,1.118,1.211),(-2,1.632,.362,0)),
    lift:("Water lift","counterweight",(1.173,2.181,.847),(-2.667,-2.213,0,0)),
}
route=[(-5,0),(4,0)]
