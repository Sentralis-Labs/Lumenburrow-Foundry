"""Relicshale. Fossil bed."""
title="Relicshale   /   Stone records"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["nature","cave"]
palette.extend("3d3239 62515a 865f52 aa8368 d9a878 f9da99 f9eac2 d06326 ffa732 778675 50605b 343741".split())


def shale(w,d,h):
    outline=[(-.51,-.36),(-.37,-.5),(.29,-.49),(.47,-.32),(.49,.22),(.26,.49),(-.34,.442),(-.493,.251)]
    for i in range(3):
        loft([[(a*w*r,b*d*r,z*h) for a,b in outline] for r,z in [(1-.043*i,.28*i),(.968-.043*i,.28*(i+1))]],17+i%2)
    loft([[(a*w*r,b*d*r,z*h) for a,b in outline] for r,z in [(.918,.831),(.854,1)]],18)


def ammonite():
    shale(2.704,.781,2.654)
    def p(i):
        r=.079+.033*i
        return (r*cos(i*.48),-.373,1.373+r*sin(i*.48))
    for i in range(30):
        rod(p(i),p(i+1),.061+.005*i,20+i%2,7)
        x,y,z=p(i)
        a=i*.48
        rod((x,y-.037,z),(x+.147*cos(a),y-.092,z+.147*sin(a)),.024+.002*i,22,5)


def fish():
    shale(3.187,1.657,.266)
    rod((-.916,0,.288),(.662,0,.288),.066,21,6)
    for s in [-1,1]:
        for i in range(9):
            x=-.749+i*.149
            rod((x,0,.291),(x-.106,s*(.169+.271*sin(.321*i)),.285),.041,20+i%2,5)
        rod((-.849,0,.29),(-1.203,.369*s,.283),.08,22,5)
        rod((.631,.119*s,.29),(1.089,.062*s,.31),.074,21,6)
    pot(.711,.061,.252,[(0,.258),(.107,.212)],21,7)
    pot(.749,.133,.338,[(0,.089),(.046,.083)],17,8)


def amber():
    shale(1.303,1.112,.523)
    pot(0,0,.352,[(0,.341),(.661,.586),(1.394,.383),(1.884,.134)],23,7)
    rod((0,-.49,1.197),(0,-.281,1.197),.335,24,9)
    for i in range(3):
        rod((0,-.486,1.084+i*.124),(0,-.532,1.084+i*.124),.084,16,8)
    for s in [-1,1]:
        for j in range(3):
            rod((0,-.503,1.082+.102*j),(s*.193,-.507,1.014+.186*j),.021,16)
        rod((s*.041,-.51,1.22),(s*.201,-.51,1.329),.064,21,6)
    rod((-.211,-.408,1.407),(.012,-.243,1.854),.061,21,6)


def fern():
    shale(1.774,2.221,.255)
    rod((-.308,-.855,.258),(.303,.86,.258),.046,25,6)
    for j in range(10):
        x=-.243+j*.051
        y=-.684+j*.142
        for s in [-1,1]:
            l=(.462-.031*j)*s
            rod((x,y,.273),(x+l,y+.18-l*.32,.277),.063-.004*j,26,5)


def fossil():
    pot(0,0,0,[(0,.685),(.384,.625),(.482,.663)],17,11)
    for i in range(7):
        r=.613-.083*i
        pot(-.014*i,.007*i,.469+.017*i,[(0,r),(.023,r)],18+i%3,11)
    for i in range(7):
        a=i*pi*2/7
        rod((.629*cos(a),.629*sin(a),.091),(.593*cos(a),.593*sin(a),.433),.086,16,5)


def track():
    shale(1.371,3.283,.194)
    for i in range(4):
        x=(-1)**i*.247
        y=(i-1.5)*.644
        pot(x,y,.186,[(0,.148),(.023,.126)],16,7)
        for j in range(3):
            a=.583*(j-1)
            rod((x,y,.21),(x+.305*sin(a),y+.291*cos(a),.211),.064,16,5)


items={
    ammonite:("Ammonite wall","shell coil",(2.306,2.553,.684),(-2.341,1.629,0,0)),
    fish:("Fish skeleton","limestone fossil",(2.739,.265,1.459),(2.371,1.74,0,0)),
    amber:("Amber insect","trapped beetle",(.958,1.947,.856),(1.341,-.341,0,0)),
    fern:("Fern slab","leaf impression",(1.534,.248,1.862),(-2.814,-.589,0,0)),
    fossil:("Petrified stump","growth rings",(1.204,.535,1.223),(-1.326,-1.69,0,0)),
    track:("Three toe trackway","dinosaur prints",(1.148,.191,2.829),(3.184,-1.131,0,0)),
}
route=[(0,2.745),(0,-2.688)]
