"""Siroccourt. Stack on three metre bays."""
title="Siroccourt   /   Desert air"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("985441 c77248 e69d66 f6c089 ffe2ab 613440 90423d 277078 47a09a 82c6b6 c78747 f1c365".split())
category="structure"


def sun(x,y,z,r):
    rod((x,y,z),(x,y-.061,z),r,27,8)
    for i in range(8):
        a=i*pi/4
        rod((x+r*1.2*cos(a),y-.03,z+r*1.2*sin(a)),(x+r*1.86*cos(a),y-.03,z+r*1.86*sin(a)),r*.162,26)


def vents():
    box(0,.092,1.5,3,.294,3,17)
    box(0,-.126,1.018,3,.252,2.036,19)
    box(0,-.126,2.847,3,.252,.306,19)
    for i in range(5):
        x=(i-2)*.681
        box(x,-.123,2.364,.276,.251,.667,19)
        if i<4:
            box(x+.341,-.05,2.356,.406,.042,.685,21)
            for j in range(3):
                box(x+.34,-.154,2.126+j*.191,.422,.109,.056,16)
    box(0,-.26,.176,3,.079,.35,18)
    box(0,-.26,2.768,3,.091,.124,20)


def catcher():
    box(0,0,.657,1.716,1.716,1.314,19)
    for s in [-1,1]:
        for t in [-1,1]:
            box(.76*s,.76*t,2.336,.196,.196,2.19,19)
        for i in range(3):
            x=(i-1)*.394
            box(x,s*.738,2.336,.084,.189,2.159,18)
            box(s*.738,x,2.336,.189,.084,2.159,18)
    for z in [1.336,3.447]:
            box(0,0,z,1.883,1.883,.168,20 if z>2 else 16)
    for a in [-1,1]:
        loft([[(s*.761,t*.055+a*s*.761,h) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]] for h in [1.334,3.467]],17)
    box(0,0,3.596,1.717,1.717,.196,19)
    sun(0,-.854,.71,.264)


def parapet():
    box(0,0,.197,3,.438,.394,19)
    box(0,0,.401,3,.473,.097,20)
    for j in range(5):
        x=(j-2)*.6
        for i in range(3):
            box(x,0,.505+i*.153,.523-i*.133,.394,.154,19 if i<2 else 18)


def oriel():
    for x in [-.653,0,.653]:
        box(x,.347,.076,.147,.168,.152,21)
        rod((x,.314,.063),(x,-.23,.481),.063,21)
    box(0,0,.451,1.785,.777,.116,16)
    box(0,0,1.131,1.532,.608,1.309,23)
    for s in [-1,1]:
        box(.794*s,0,1.111,.088,.657,1.342,16)
    for i in range(11):
        box((i-5)*.151,-.328,1.129,.048,.09,1.264,26)
    for i in range(6):
        box(0,-.369,.584+i*.218,1.611,.064,.049,26)
    box(0,0,1.807,1.848,.836,.147,21)
    box(0,0,1.922,1.751,.789,.092,26)


def arch():
    for s in [-1,1]:
        box(1.234*s,0,1.5,.532,.502,3,19)
        box(1.219*s,0,.236,.562,.55,.472,18)
        box(1.198*s,0,1.96,.604,.605,.128,20)
        for i in range(6):
            a=i*pi/12
            b=a+pi/12
            loft([[(s*.969*cos(t),y,h) for t,h in [(a,1.948+.823*sin(a)),(b,1.948+.823*sin(b)),(b,3),(a,3)]] for y in [-.25,.25]][::s],19)
            loft([[(s*r*cos(t),y,1.948+.856*r*sin(t)) for t,r in [(a,.958),(b,.958),(b,1.129),(a,1.129)]] for y in [-.296,.296]][::s],20 if i%2 else 18)


def stairs():
    for i in range(15):
        y=(i-7)*.28
        box(0,y,(i+1)*.1,1.5,.28,.2*(i+1),19)
        box(0,y-.127,(i+1)*.2-.037,1.502,.059,.073,16)


items={
    vents:("Breeze bay","vent wall",(3,3,.494),([(-3,0,0,0),(-3,0,3,0),(3,0,0,0)])),
    arch:("Portal","courtyard arch",None,(0,0,0,0)),
    oriel:("Shaded lattice","window screen",None,(-3,-.624,3.617,0)),
    catcher:("Cross draft","wind tower",(1.74,3.667,1.74),(-3,.231,6,0)),
    parapet:("Tooth crown","roof edge",(3,.637,.432),(0,0,3,0)),
    stairs:("Roof stair","exterior steps",None,(3,-2.35,0,0)),
}
proxies={"arch":[proxy(s*1.221,1.5,0,.558,3,.501) for s in [-1,1]]+[proxy(0,2.725,0,1.884,.55,.5)],
         "stairs":[proxy(0,(i+1)*.1,(7-i)*.28,1.5,.2*(i+1),.28) for i in range(15)]}
route=[(0,2.7),(0,-2.6)]
