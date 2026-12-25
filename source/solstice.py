"""Solstice. A nine-bay shrine court on a one-meter grid."""
from source.mesh import box, rod, pot, loft, palette
from math import sin, cos, tau

palette.extend("254257 346477 59b59e e8bf65 fff0ca 4b4459 8d8492".split())
category = "structure"
title = "Solstice   /   Shrine court"
sides = (-1,1)


def slab():
    box(0,0,.049,1,1,.098,16)
    box(0,0,.101,.979,.979,.006,17)
    for i in sides:
        for j in sides:
            box(.437*i,.437*j,.109,.062,.062,.01,19)


def sun():
    slab()
    pot(0,0,.104,[(0,.268),(.012,.268)],19,12)
    pot(0,0,.116,[(0,.189),(.004,.189)],20,12)
    for j in range(12):
        a=j*tau/12
        loft([[(r*cos(t),r*sin(t),z) for t,r in [(a-.16,.29),(a,.423 if j%3==0 else .379),(a+.16,.29)]]
              for z in (.104,.117)],19 if j%2 else 18)


def border():
    slab()
    for i in sides:
        box(0,i*.14,.109,1,.047,.01,19)
    for j in range(5):
        x=(j-2)*.2
        pot(x,0,.104,[(0,.078),(.011,.078)],18 if j%2 else 20,4)
    for i in sides:
        for j in (-1,0,1):
            box(j*.238,i*.306,.109,.175,.061,.01,16)


def turn():
    slab()
    for i in sides:
        w=.5+i*.14
        box(.5-w/2,-i*.14,.109,w,.047,.01,19)
        box(-i*.14,.5-w/2+.012,.109,.047,w-.024,.01,19)
    for x,y in [(.4,0),(.2,0),(0,.2),(0,.4)]:
        pot(x,y,.104,[(0,.078),(.011,.078)],20 if x+y>.3 else 18,4)
    pot(0,0,.104,[(0,.093),(.011,.093)],19,8)
    for j in range(4):
        a=tau*(.52+.067*j)
        pot(.325*cos(a),.325*sin(a),.104,[(0,.074),(.014,.074)],18,5)


def moon():
    slab()
    pot(-.054,0,.104,[(0,.333),(.009,.333)],20,16)
    pot(.061,.075,.113,[(0,.279),(.004,.279)],17,16)
    for x,y,r in [(.145,.115,.111),(.313,-.181,.074),(-.25,.31,.064)]:
        pot(x,y,.103,[(0,r),(.017,r)],19,4)


def niche():
    box(0,0,.129,1,.83,.258,22)
    box(0,.253,1.084,.883,.187,1.66,21)
    for i in sides:
        x=i*.368
        box(x,.046,1.01,.16,.442,1.52,22)
        for z in (.362,1.762):
            box(x,.036,z,.217,.468,.168,17)
            box(x,.036,z+.044,.226,.478,.044,19)
    box(0,0,1.921,.988,.81,.184,22)
    loft([[(x*w,y*.36,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for w,z in [(.481,2.013),(.042,2.392)]],17)
    pot(0,0,2.392,[(0,.062),(.108,.015)],19,6)
    rod((0,.133,1.286),(0,.176,1.286),.268,19,12)
    rod((0,.114,1.286),(0,.133,1.286),.191,18,10)
    pot(0,-.095,.258,[(0,.202),(.357,.115),(.461,.218)],16,8)
    pot(0,-.095,.719,[(0,.205),(.078,.242)],19,8)
    pot(0,-.095,.797,[(0,.063),(.126,.133),(.338,.012)],20,6)


def brazier():
    pot(0,0,0,[(0,.291),(.102,.291),(.176,.195),(.232,.124),(.714,.112)],22,8)
    for z in (.27,.589):
        pot(0,0,z,[(0,.154),(.054,.154)],19,8)
    pot(0,0,.714,[(0,.126),(.168,.321),(.224,.321)],16,10)
    pot(0,0,.938,[(0,.342),(.063,.342)],19,10)
    pot(0,0,1.001,[(0,.28),(.006,.28)],21,10)
    for i in (-1,0,1):
        pot(.121*i,0,1.007,[(0,.084),(.106,.108),(.411-.164*abs(i),.014)],18 if i else 20,6)


size=(1,.12,1)
items = {
    sun: ("Sun disk","floor rays inlay",size,(0,0,0,0)),
    border: ("Processional band","floor edge stripe",size,[(0,y,0,0) for y in sides]+[(x,0,0,90) for x in sides]),
    turn: ("Gilded corner","floor elbow bend",size,[(-1,-1,0,0),(1,-1,0,90),(1,1,0,180),(-1,1,0,270)]),
    moon: ("Moon phase","floor crescent stars",size,(0,-2,0,0)),
    niche: ("Votive niche","altar shrine crystal",(.96,2,.75),(0,1,.12,0)),
    brazier: ("Offering bowl","flame pedestal",(.52,.98,.52),[(i,1,.12,0) for i in sides]),
}
route_height=1.03
route=[(0,2.23),(0,-.16)]
