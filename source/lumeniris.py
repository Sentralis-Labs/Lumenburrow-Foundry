"""Lumeniris. Static mirror hall ornaments."""
title="Lumeniris   /   Mirror vault"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("17162e 262543 37385b 4a5376 6379a2 8e5746 c88746 f6bb5a ffe795 275477 3faec0 9be8d6 ebc9e9".split())
category="structure"
theme=["fantasy","dungeon"]


def rim(x,y,z,r,width,c,n=12):
    for j in range(n):
        a=2*pi*j/n
        b=2*pi*(j+1)/n
        rod((x+r*cos(a),y,z+r*sin(a)),(x+r*cos(b),y,z+r*sin(b)),width,c)


def foot(r):
    pot(0,0,0,[(0,r),(.155,r),(.286,r*.774)],17,8)
    pot(0,0,.162,[(0,r*.967),(.071,r*.911)],22,8)


def mirror(x,z,r):
    rod((x,.058,z),(x,-.06,z),r,22,12)
    rod((x,-.056,z),(x,-.079,z),r*.878,25,12)
    rod((x,-.074,z),(x,-.09,z),r*.775,26,12)
    for j in [0,.27]:
        rod((x-r*(.42-j),-.094,z-r*.351),(x+r*(.132+j),-.094,z+r*.442),.042*r,27)
    for i in range(4):
        a=i*pi/2
        rod((x+.881*r*cos(a),-.108,z+.881*r*sin(a)),(x+.881*r*cos(a),-.046,z+.881*r*sin(a)),.124*r,24)


def pivot():
    foot(.599)
    pot(0,0,.251,[(0,.281),(.439,.144),(.573,.248)],19,8)
    mirror(0,1.461,.719)
    rim(0,0,1.461,.845,.073,23,8)
    rod((-.965,0,1.461),(.966,0,1.461),.066,17)


def twins():
    foot(.772)
    for s in [-1,1]:
        x=s*.629
        rod((0,.096,.232),(x,.116,1.313+s*.164),.117,19,6)
        mirror(x,1.313+s*.164,.487)
    rod((-.178,0,.236),(.229,0,1.901),.074,23)
    rod((.231,-.123,1.915),(.231,.067,1.915),.142,27)


def prism():
    foot(.768)
    pot(0,0,.276,[(0,.426),(.412,.289),(.563,.547)],19,7)
    pot(0,0,.813,[(0,.537),(.106,.546)],23,7)
    pot(0,0,.901,[(0,.16),(.52,.504),(1.284,.054)],27,3)
    for i in range(3):
        a=(i+.5)*pi*2/3
        x,y=.469*cos(a),.469*sin(a)
        pot(x,y,.856,[(0,.121),(.53,.049)],22,5)


def shutter():
    for s in [-1,1]:
        x=.867*s
        box(x,0,.134,.386,.896,.268,17)
        box(x,0,1.229,.181,.218,2.458,19)
        pot(x,0,2.374,[(0,.168),(.371,.021)],23,6)
    for j in range(7):
        z=.487+.278*j
        box(0,0,z,1.654,.096,.237,17+j%2)
        box(0,-.054,z-.088,1.577,.043,.041,22)
        for s in [-1,1]:
            rod((s*.625,-.063,z+.028),(s*.743,-.063,z+.028),.031,27)


def receiver():
    foot(.518)
    pot(0,0,.237,[(0,.284),(.659,.226),(.817,.379)],18,8)
    for j in range(8):
        a=j*pi/4
        x,z=.437*cos(a),1.388+.437*sin(a)
        rod((x*.75,0,1.388+.75*(z-1.388)),(x*1.38,0,1.388+1.38*(z-1.388)),.099,23)
    for i,c in enumerate([17,22,16,27]):
        rod((0,-.058*i,1.388),(0,-.062*(i+1),1.388),.431-.084*i,c,8)


def iris():
    for s in [-1,1]:
        x=1.232*s
        box(x,0,1.641,.302,.586,3.282,18)
        for z in [.189,2.977]:
            box(x,0,z,.451,.766,.321,22)
    box(0,0,3.22,2.937,.737,.372,17)
    for j in range(5):
        rod((.37*(j-2),-.359,3.221),(.37*(j-2),-.412,3.221),.111,23 if j%2 else 27,4)
    box(0,0,.212,2.072,1.321,.424,18)
    for s in [-1,1]:
        for j in [1,2]:
            box(0,s*(.477+j*.361),.071*(3-j),2.071,.363,.142*(3-j),19)
    rim(0,-.126,1.616,1.423,.164,21,12)
    rim(0,-.193,1.616,1.284,.074,23,12)
    for j in range(8):
        a=j*pi/4
        rod((1.332*cos(a),-.205,1.616+1.332*sin(a)),(1.332*cos(a),-.361,1.616+1.332*sin(a)),.101,27)


items={
    pivot:("Pivot mirror","silver glass",(1.254,1.984,.536),(-3.517,1.874,0,0)),
    iris:("Iris gate","round passage",None,(0,1.94,0,0)),
    shutter:("Slatted shutter","beam stop",(1.832,2.45,.344),(3.613,1.97,0,0)),
    twins:("Linked mirrors","double reflection",(1.932,1.592,.599),(-3.594,-1.572,0,0)),
    receiver:("Light target","receiver",(.791,1.751,.61),(2.224,-1.621,0,0)),
    prism:("Prism stand","three faces",(1.166,1.531,1.122),(4.222,-1.549,0,0)),
}
proxies={"iris":[proxy(s*1.197,1.59,0,.476,3.18,.682) for s in [-1,1]]+[proxy(0,2.947,0,2.311,.899,.646),proxy(0,.212,0,2.072,.424,1.321)]+[proxy(0,.071*(3-j),s*(.477+j*.361),2.071,.142*(3-j),.361) for s in [-1,1] for j in [1,2]]}
route=[(0,-3.916),(0,.641)]
route_height=1.359
