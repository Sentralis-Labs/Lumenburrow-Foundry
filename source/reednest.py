"""Reednest. Pond edge and floating brood."""
title="Reednest   /   Pond farm"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("4f3036 75412d ab653e cb8750 f3bd58 ffe69a 416636 91ac49 c3cb56 286883 4ca7ae 90ded0".split())
category="structure"


def pond():
    loft([[(r*3.274*cos(i*pi/12),r*2.159*sin(i*pi/12),z) for i in range(24)] for r,z in [(.98,0),(1,.253),(.951,.408),(.872,.416),(.716,.156)]],22)
    loft([[(r*3.274*cos(i*pi/12),r*2.159*sin(i*pi/12),z) for i in range(24)] for r,z in [(.761,.168),(.861,.368)]],26)
    for i in range(11):
        a=i*2.387
        box(2.322*cos(a),1.39*sin(a),.374,.279+.09*sin(i),.06,.018,27)
    for i in range(6):
        t=i*.513
        pot(2.656*cos(t),1.761*sin(t),.311,[(0,.239),(.172,.224),(.239,.099)],22+i%2,7)


def hut():
    for s in [-1,1]:
        rod((-.802,s*.464,.159),(.802,s*.464,.159),.159/cos(pi/8),17,8)
        box(.556*s,0,.726,.103,.926,.816,18)
        loft([[(x*s,y,z) for x,z in [(0,1.476),(.837,.862),(.837,1.087),(0,1.699)]] for y in [-.674,.674]][::-s],20)
        for j in range(6):
            y=(j-2.5)*.216
            rod((.012*s,y,1.687),(.873*s,y,1.048),.052,19)
    box(0,0,.336,1.551,1.287,.123,17)
    box(0,.417,.826,1.188,.111,1.069,18)
    pot(0,-.102,.386,[(0,.371),(.121,.391),(.134,.284),(.064,.226)],21,9)


def ramp():
    for i in range(5):
        h=.085*(i+1)
        box(0,(i-2)*.239,h/2,1.271,.237,h,18+i%2)
        box(0,(i-2)*.239-.094,h,.1+1.182,.064,.031,17)
    for s in [-1,1]:
        rod((s*.592,-.499,.067),(s*.592,.514,.451),.059,17,6)


def reeds():
    box(0,0,.071,2.298,.274,.142,17)
    for i in range(17):
        x=(i-8)*.132
        h=1.136+.349*cos(4*i)
        t=x+.093*cos(i)
        rod((x,0,.113),(t,.073*sin(i),h),.033,22,5)
        rod((x,0,.126),(x+.133,-.19,h*.746),.063,23)
        rod((x,0,.293),(x-.137,.079,h*.682),.068,24)
        if i%2==0:
            pot(t,.073*sin(i),h-.073,[(0,.059),(.21,.065),(.254,.016)],17,6)


def brood():
    for i,(x,y,r) in enumerate([(-.63,-.16,.32),(-.017,.143,.143),(.359,.026,.149),(.74,.207,.137)]):
        c=17 if not i else 20
        loft([[(x+a*r*cos(j*pi/4),y+b*r*sin(j*pi/4),z*r) for j in range(8)] for a,b,z in [(.794,.512,0),(1.114,.716,.493),(.623,.428,1.06)]],c)
        rod((x+.57*r,y,.72*r),(x+1.36*r,y,.951*r),.257*r,c,5)
        pot(x-.814*r,y,.664*r,[(0,.341*r),(.681*r,.473*r),(1.114*r,.367*r),(1.241*r,.201*r)],22 if i==0 else 21,8)
        box(x-1.388*r,y,1.131*r,.691*r,.436*r,.211*r,19)
        for s in [-1,1]:
            pot(x-1.021*r,y+.364*s*r,1.388*r,[(0,.093*r),(.151*r,.079*r)],16,5)
            rod((x-.086*r,y+.593*s*r,.566*r),(x+.849*r,y+.424*s*r,.728*r),.253*r,25 if i==0 else 21,6)


def raft():
    for i in range(6):
        x=(i-2.5)*.169
        rod((x,-.421,.086),(x,.421,.086),.086/cos(pi/8),17+i%2,8)
    for s in [-1,1]:
        box(0,.331*s,.18,1.013,.093,.072,20)
    pot(0,0,.152,[(0,.233),(.157,.317),(.161,.276),(.073,.211)],18,10)
    pot(0,0,.216,[(0,.217),(.063,.234),(.12,.031)],21,9)


items={
    pond:("Greenbank pool","pond edge",None,(0,.421,0,0)),
    hut:("Floating roost","thatch shelter",(1.288,1.181,1.072),(-1.133,.97,.368,0)),
    ramp:("Wading treads","pond steps",None,(0,-2.061,0,0)),
    reeds:("Reed blind","cattail screen",(2.271,1.254,.289),(1.396,2.451,0,0)),
    brood:("Duck family","drake ducklings",None,(.184,-.358,.368,0)),
    raft:("Feed raft","grain dish",None,(1.771,.533,.368,0)),
}
categories={"brood":"animal"}
proxies={"ramp":[proxy(0,.0425*(i+1),.239*(2-i),1.269,.085*(i+1),.239) for i in range(5)]}
route_height=1.357
route=[(0,3.129),(0,.761)]
