"""Arborbend. Three metre garden walk."""
title="Arborbend   /   Under the vines"
from source.mesh import box,rod,pot,palette,loft
from math import pi,sin,cos
from source.collision import box as proxy
category="structure"
theme=["fantasy","medieval"]
palette.extend("312338 58374a 855451 b57659 e6b678 1c4744 326254 629059 9ab556 623786 9152b4 b576d9 daa2e4 f6d4e8".split())



def pier(x):
    box(x,0,.157,.341,.331,.314,17)
    box(x,0,1.453,.172,.184,2.474,18)
    for z in [.331,2.493]:box(x,0,z,.227,.216,.089,20)
    box(x,0,2.686,.277,.246,.108,17)


def pair():
    for x in (-1.18,1.18):
        pier(x)
        rod((x,0,2.014),(.557*x,0,2.741),.084,19)
    box(0,0,2.809,2.869,.227,.138,18)


def lattice():
    for x in (-1.18,1.18):box(x,0,.089,.151,3,.178,17)
    for i in range(10):box(0,-1.35+.3*i,.218,2.878,.092,.08,19)
    for x in range(-3,4):box(.326*x,0,.291,.054,3,.066,18)


def fan():
    box(0,0,.203,.884,.382,.406,17)
    box(0,0,.388,.942,.417,.078,20)
    for j in range(-3,4):
        rod((.068*j,0,.377),(.336*j,0,2.183-.072*abs(j)),.044,19)
    for j in range(4):
        w=.469+.172*j
        box(0,-.046,.864+j*.332,w*2,.06,.062,18)
    for s in [-1,1]:
        for j in range(4):
            pot(s*(.232+.088*j),-.111,.621+.316*j,[(0,.05),(.14,.197),(.25,.061)],22+j%3,5)


def gate():
    for s in [-1,1]:
        x=s*1.18
        pier(x)
        box(x,0,2.809,.238,.207,.138,18)
        for i in range(4):
            box(x+s*.041,-.219-i*.172,.659,.103,.127,1.277-.086*i,19)
        for z in [.239,.817]:
            box(x,-.449,z,.106,.818,.092,17)
            rod((x,-.153,z),(x,-.153,z+.137),.067,20,8)
        rod((x,-.142,2.344),(0,-.142,2.88),.097,19)
    box(0,-.139,2.667,.345,.16,.492,21)
    pot(0,-.236,2.623,[(0,.041),(.132,.161),(.237,.072)],27,6)


def bench():
    for x in (-1.071,1.071):
        box(x,0,.326,.614,.653,.652,18)
        for z in [.143,.593]:box(x,0,z,.658,.684,.076,17)
        for j in range(5):
            a=j*.4*pi
            pot(x+.182*cos(a),.176*sin(a),.631,[(0,.127),(.234,.223),(.371,.106)],21+j%4,5)
    for j in range(4):
        box(0,(j-1.5)*.143,.472,1.541,.137,.086,19)
    for x in [-.673,.673]:box(x,0,.214,.118,.521,.428,17)


def deck():
    for x in (-.723,.723):box(x,0,.063,.143,3,.126,17)
    for j in range(12):
        box(0,-1.375+j*.25,.164,2,.25,.076,18+int(j%3==1))
        for x in [-.723,.723]:box(x,-1.375+j*.25,.202,.027,.023,.002,17)


items={
    pair:("Brace pair","twin piers",None,[(0,y,0,0) for y in [-1.5,1.5,4.5]]),
    lattice:("Vine roof","cross lattice",None,[(0,y,2.878,0) for y in [-3,0,3]]),
    fan:("Fan trellis","vine screen",(1.478,1.918,.17),(-3.33,-1.65,0,30)),
    gate:("Open gate","flower crest",None,(0,-4.5,0,0)),
    bench:("Planter seat","end boxes",(2.736,.512,.575),(2.864,0,0,-90)),
    deck:("Garden deck","three metres",(2,.202,3),[(0,y,0,0) for y in [-3,0,3]]),
}
proxies={
    "pair":[proxy(x,1.382,0,.327,2.764,.322) for x in [-1.18,1.18]]+[proxy(0,2.81,0,2.87,.136,.225)],
    "gate":[proxy(x,1.398,0,.331,2.796,.322) for x in [-1.18,1.18]]+
           [proxy(x,.556,.506,.171,1.112,.666) for x in [-1.18,1.18]]+[proxy(0,2.662,.139,2.296,.371,.158)],
    "lattice":[proxy(0,.221,0,2.862,.086,3)],
}
route=[(0,4.1),(0,-4.1)]
route_height=1.112
