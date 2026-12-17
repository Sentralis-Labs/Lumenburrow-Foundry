"""Nightspan. Two metre basalt passage kit."""
title="Nightspan   /   Rift crossing"
from source.mesh import pot,box,rod,palette
from source.collision import box as proxy
palette.extend("20192e 332844 4a405d 665575 89748b 9a4547 fc733e ffca5c".split())
category="structure"
theme=["fantasy","dungeon"]


def slab(x,y,w,d,c):
    box(x,y,.326,w,d,.252,c)
    box(x,y,.476,w,d,.048,c+1)


def beacon(x,y,h):
    pot(x,y,.5,[(0,.151),(h,.167)],17,6)
    pot(x,y,.5+h,[(0,.179),(.123,.151)],22,6)
    pot(x,y,.608+h,[(0,.144),(.187,.061)],23,6)


def path():
    for i in range(4):
        for s in [-1,1]:
            slab(i-1.5,s*.5,1,1,17+(i+s//2)%2)
    for s in [-1,1]:
        box(0,s*.879,.589,4,.241,.178,16)
        box(0,s*.883,.681,3.879,.064,.016,22)
        box(0,s*.74,.101,4,.45,.202,16)


def crossing():
    for i in range(8):
        slab(i*.5-1.75,0,.5,2,17+i%2)
    for s in [-1,1]:
        for t in [-1,1]:
            beacon(s*1.78,t*.798,.665)
            box(s*1.756,t*.733,.113,.477,.49,.226,16)
        box(0,s*.812,.94,3.522,.116,.146,16)
        box(0,s*.82,1.024,3.49,.053,.026,22)
        for j in [-1,0,1]:
            box(j*.88,s*.807,.697,.137,.137,.435,17)


def court():
    for i in [-1,0,1]:
        for j in [-1,0,1]:
            slab(i*1.5,j*1.5,2-abs(i),2-abs(j),17+(i+j)%2)
    box(0,0,.101,3.874,3.874,.202,16)
    for s in [-1,1]:
        for t in [-1,1]:
            beacon(s*1.578,t*1.578,1.034)


def elbow():
    slab(-1.5,0,1,2,17)
    slab(0,0,2,2,18)
    slab(0,1.5,2,1,17)
    box(-.533,0,.103,2.922,1.946,.206,16)
    box(0,1.459,.103,1.935,1.05,.206,16)
    for j in range(6):
        x,y=(-1.734+.414*j,-.812)
        pot(x,y,.495,[(0,.184),(.274+.156*(j%3),.158)],17+j%3,6)
    box(.841,.591,.721,.31,2.818,.442,16)
    beacon(.79,-.793,.826)


def stairs():
    for j in range(8):
        h=.5+j*.15
        box(-1.75+j*.5,0,h/2,.5,2,h,17+j%3)
        for s in [-1,1]:
            box(-1.932+j*.5,s*.814,h-.037,.139,.275,.085,22)


def breach():
    slab(-1.5,0,1,2,17)
    box(-1.433,0,.116,1.127,1.947,.232,16)
    for j,n in enumerate([2,4,1,3,2]):
        y=-.8+.4*j
        slab(-1+.209*n,y,.418*n,.4,17+j%3)
        box(-1+.418*n-.052,y,.287,.091,.326,.102,22)


def rails(h):
    return [proxy(0,.359,0,4,.282,2)]+[proxy(0,.5+h/2,s*.826,4,h,.318) for s in [-1,1]]


items={
    path:("Ember path","floor strip",None,(-4,0,0,0)),
    crossing:("Watch bridge","railing torches",None,(0,0,0,0)),
    court:("Four way landing","crossing plaza",None,(4,0,0,0)),
    elbow:("Left turn","corner curb",None,(-4,-5,0,0)),
    stairs:("Rising flight","eight treads",None,(0,-5,0,0)),
    breach:("Shattered end","broken ledge",None,(4,-5,1.05,0)),
}
proxies={
    "path":rails(.179),
    "crossing":rails(.963),
    "court":[proxy(0,.25,0,4,.5,4)]+[proxy(1.578*s,1.129,t*1.578,.366,1.258,.366) for s in [-1,1] for t in [-1,1]],
    "elbow":[proxy(-.5,.25,0,3,.5,2),proxy(0,.25,-1.5,2,.5,1),proxy(-.5,.796,.81,3,.592,.35),proxy(.841,.721,-.591,.31,.442,2.818)],
    "stairs":[proxy(-1.75+j*.5,.25+.075*j,0,.5,.5+.15*j,2) for j in range(8)],
    "breach":[proxy(-1.5,.25,0,1,.5,2)]+[proxy(-1+.209*n,.25,.8-.4*j,.418*n,.5,.4) for j,n in enumerate([2,4,1,3,2])],
}
route=[(-5.6,0),(5.6,0)]
route_height=1.415
