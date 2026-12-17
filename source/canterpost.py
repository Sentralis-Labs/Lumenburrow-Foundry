"""Canterpost. Riding school."""
title="Canterpost   /   Schooling ground"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
theme=["fantasy","medieval"]
category="structure"
palette.extend("392334 602f30 824335 ad6034 d88448 f1ad60 f6dfad 943249 c24a53 263d4a 2d6a6e 5e9792".split())


def ring(x,y,z,r,c,n=10):
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n
        rod((x+r*cos(a),y,z+r*sin(a)),(x+r*cos(b),y,z+r*sin(b)),.024,c,6)


def block():
    for i in range(3):
        y=(i-1)*.348
        box(0,y,.106*(i+1),.783,.341,.212*(i+1),18)
        box(0,y,.212*(i+1)+.025,.826,.343,.05,19)
    for y in [-.352,.364]:
        box(.373,y,.551,.079,.071,1.102,17)
    rod((.372,.409,1.081),(.372,-.408,1.081),.059,20,6)


def low():
    for s in [-1,1]:
        for t in [-1,1]:
            rod((s*1.1,.277*t,.054),(s*1.1,-.28*t,.574),.08,19)
            box(1.1*s,.276*t,.038,.136,.134,.076,17)
    for i in range(7):
        x=(i-3.5)*.36
        rod((x,0,.326),(x+.36,0,.326),.089,22 if i%2 else 23,8)


def cross():
    for s in [-1,1]:
        box(s*1.382,0,.719,.138,.139,1.438,26)
        box(s*1.382,0,.095,.242,1.12,.19,25)
        pot(s*1.382,0,1.407,[(0,.149),(.061,.142),(.224,.023)],21,6)
        for j in range(7):
            box(s*1.382,-.079,.386+.134*j,.068,.027,.046,22)
        for i in range(7):
            def pos(k):
                return (-1.361+k*.389,.077*s,.707+s*(k-3.5)*.131)
            rod(pos(i),pos(i+1),.079,22 if i%2 else 27,8)


def brush():
    box(0,0,.208,2.653,.674,.416,18)
    for s in [-1,1]:
        box(1.203*s,0,.337,.227,.796,.674,17)
        for z in [.121,.369,.589]:
            box(0,.378*s,z,2.653,.072,.103,19)
    for i in range(11):
        for s in [-1,1]:
            x=(i-5)*.207
            rod((x,s*.203,.377),(x+.11*cos(i*2),s*.098,.986+.157*sin(i*3.61+s)),.158,14 if i%3 else 13,6)


def letter():
    loft([[(x*w,y*w,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]] for w,z in [(.313,0),(.195,.618)]],22)
    for s in [-1,1]:
        rod((.136*s,-.306,.111),(0,-.231,.51),.039,25)
    box(0,-.286,.273,.211,.041,.042,25)
    pot(0,0,.613,[(0,.179),(.091,.144)],26,8)


def entry():
    for s in [-1,1]:
        x=1.962*s
        box(x,0,1.931,.234,.317,3.862,17)
        box(x,0,.26,.468,.577,.52,18)
        for z in [.593,2.611,3.612]:
            box(x,0,z,.298,.387,.127,21)
        rod((x,0,2.996),(s*1.394,0,3.701),.106,19,6)
        box(x,-.163,1.756,.286,.103,1.311,26)
    box(0,0,3.817,4.579,.314,.289,18)
    box(0,-.179,3.814,1.634,.107,.505,25)
    for x in [-.554,0,.554]:
        ring(x,-.25,3.816,.175,21)


items={
    block:("Mounting stairs","mount block",None,(-2.692,-2.225,0,0)),
    low:("Low cavaletti","ground pole",(2.498,.501,.319),(3.518,-2.009,0,0)),
    cross:("Crossed poles","jump rails",(2.879,1.164,.253),(-3.782,.131,0,0)),
    brush:("Brush hurdle","hedge jump",(2.63,.917,.777),(3.884,.113,0,0)),
    letter:("Arena marker","letter A",(.47,.638,.479),(-1.823,-1.221,0,0)),
    entry:("Schooling gate","ring crest",None,(0,2.443,0,0)),
}
proxies={
    "entry":[proxy(s*1.962,1.942,0,.403,3.884,.417) for s in [-1,1]]+[proxy(0,3.662,0,3.558,.579,.349)],
    "block":[proxy(0,.106*(i+1)+.025,(1-i)*.348,.81,.212*(i+1)+.05,.348) for i in range(3)],
}
route=[(0,3.016),(0,-3.439)]
