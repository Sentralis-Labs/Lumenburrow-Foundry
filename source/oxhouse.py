"""Ox Team Shelter and Wide Yoke Bays. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("2b292a 4e322c 714431 99613d c08350 dca762 f4ce82 f4e4c0 922f29 ab4633 c06a49 494955 697078 98a39e 736839 c1ad64".split())
theme = ["medieval","farm","livestock"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Ox Team Shelter and Wide Yoke Bays"


def pads():
    box(0,0,.064,3,3,.128,17)
    for i in range(12):
        x = (i-5.5)*.25
        box(x,0,.141,.25,3,.052 if i in (3,8) else .078,19+i%2)
    for x in (-.625,.625):
        box(x,0,.14,.239,3,.068,30)
        for i in range(8):
            box(x,(i-3.5)*.351,.167,.214,.116,.026,28)


def bay():
    for s in sides:
        box(s*1.377,0,1.215,.246,.232,2.43,18)
        box(s*1.377,0,.231,.244,.321,.462,27)
    box(0,0,2.491,3,.258,.218,17)


def yoke():
    bay()
    box(0,.021,1.215,2.571,.143,2.421,23)
    for s in sides:
        x = s*.617
        for t in sides:
            rod((x+t*.221,-.075,1.607),(x+t*.187,-.206,.964),.062,18,6)
        rod((x-.193,-.207,.979),(x+.194,-.207,.979),.069,19,6)
        box(x,-.091,1.619,.457,.199,.212,19)
    box(0,-.098,1.511,2.477,.171,.163,20)
    for x in (-.989,0,.989):
        box(x,-.149,1.523,.114,.163,.287,27)
    for z in (.22,2.198):
        box(0,-.093,z,2.611,.083,.173,25)


def span():
    bay()
    for x in (-1.209,1.209):
        box(x,0,1.184,.155,.2,2.352,24)
        for z in (.575,2.023):
            box(x,0,z,.2,.243,.106,27)
        rod((x,0,1.911),(x*.61,0,2.416),.121,18)
    for i in range(8):
        x = (i-3.5)*.287
        rod((x,-.083,2.487),(x,-.157,2.487),.054,21,6)


def windbreak():
    bay()
    for i in range(9):
        x = (i-4)*.287
        box(x,0,.719,.281,.127,1.438,23)
        box(x,.016,1.911,.13,.134,.987,24+i%2)
    box(0,0,1.445,2.701,.232,.172,17)
    for s in sides:
        rod((s*1.321,-.093,.204),(0,-.093,1.407),.087,18)


def tether():
    for s in sides:
        x = s*.977
        box(x,0,.136,.296,.331,.272,27)
        box(x,0,.589,.177,.154,.971,18)
        box(x,0,1.087,.216,.204,.154,24)
    box(0,0,.817,2.408,.171,.184,19)
    for x in (-.581,.581):
        rod((x,-.069,.824),(x,-.184,.824),.068,27,6)
        for i in range(8):
            a,b = tau*i/8,tau*(i+1)/8
            rod((x+.127*cos(a),-.158,.709+.127*sin(a)),(x+.127*cos(b),-.158,.709+.127*sin(b)),.026,28,5)


def buffers():
    for s in sides:
        x = s*1.097
        pot(x,0,0,[(0,.179),(.221,.167),(.988,.111)],18,8)
        for z in (.266,.746):
            pot(x,0,z,[(0,.169),(.112,.166)],23,8)
    box(0,0,.081,2.279,.223,.162,27)
    for i in range(7):
        box((i-3)*.262,0,.163,.197,.196,.081,25)


def chaff():
    box(0,0,.065,2.382,.514,.13,18)
    for y in (-.253,.253):
        box(0,y,.173,2.438,.062,.295,17)
    for i in range(9):
        x = (i-4)*.245
        pot(x,0,.104,[(0,.207),(.236,.226),(.302,.137)],21+i%2,7)
        for s in sides:
            rod((x,0,.27),(x+.145*s,.111*s,.453+.127*sin(i)),.032,31)


def eaves():
    for i in range(12):
        x = (i-5.5)*.25
        loft([[(u,y,z) for y,z in [(-1.443,.045),(.291,.339),(.291,.465),(-1.443,.171)]]
              for u in (x-.125,x+.125)],24+i%2)
    box(0,-.042,.188,3,.26,.376,18)
    box(0,-1.372,.101,3,.133,.164,23)


items = {
    pads: ("Ox bay tread timbers","bedded floor",(3,.18,3),[(x,0,0,0) for x in (-3,0,3)]),
    yoke: ("Paired yoke recess","fitted yoke",(3,2.6,.308),(-3,1.21,0.18,0)),
    span: ("Wide horn clearance","portal opening",None,(0,1.21,0.18,0)),
    windbreak: ("Louvered horn barrier","draft screen",(3,2.6,.241),(3,1.21,0.18,0)),
    tether: ("Twin tether rings","tie rail",(2.211,1.112,.229),(-3,-1.14,0.18,0)),
    buffers: ("Hoof stop pair","low barrier",(2.403,.388,.257),(0,-1.211,0.18,0)),
    chaff: ("Replenishment straw curb","bedding cache",(2.416,.408,.56),(3,-1.131,0.18,0)),
    eaves: ("Sloping ox bay visor","roof canopy",None,[(x,1.21,2.78,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.090

proxies = {
    "span": [proxy(s*1.318,1.178,0,.364,2.356,.262) for s in sides]+[proxy(0,2.49,0,3,.22,.258)],
    "eaves": [proxy(0,.187,.521,3,.374,1.689)],
}
