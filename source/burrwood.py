"""Burrwood. Autumn chestnuts on uneven woodland ground."""
title="Burrwood   /   Chestnut fall"
from source.mesh import loft,pot,rod,box,palette
from math import sin,cos,pi
category="vegetation"
theme=["autumn","forest"]
palette.extend("422636 674136 8c5036 b26236 e39032 f2b547 f4d076 9c352b c24927 6b3634 6c7836 a58e3a d0a542".split())


def crown(x,y,z,r,c):
    loft([[(x+w*r*cos(i*pi/3),y+w*r*.856*sin(i*pi/3),z+h*r) for i in range(6)] for h,w in [(-.47,.558),(.051,1),(.566,.437)]],c)


def chestnut():
    loft([[(x+r*cos(i*pi/3),r*sin(i*pi/3),z) for i in range(6)] for x,z,r in [(0,0,.731),(.04,.473,.451),(-.143,1.854,.366),(.216,3.131,.245),(.168,4.116,.142)]],17)
    for i in range(4):
        a=i*pi/2+.263
        x=1.41*cos(a)
        y=1.41*sin(a)
        z=2.691+.26*i
        rod((-.091,0,1.489+i*.245),(x,y,z),.207,18,4)
        crown(x,y,z+.276,1.49-.088*i,[24,19,23,20][i])
    crown(.161,.03,4.378,1.748,21)


def stool():
    pot(0,0,0,[(0,.651),(.429,.493),(.461,.387)],17,6)
    for j in range(5):
        a=j*pi*2/5
        x=.917*cos(a)
        y=.917*sin(a)
        h=1.267+j*.266
        rod((x*.324,y*.324,.197),(x,y,h),.124,18)
        crown(x,y,h+.131,.724,19+j%3)
    pot(0,0,.448,[(0,.241),(.043,.222)],22,6)


def burs():
    for j in range(3):
        x,y=[(-.247,.064),(.113,-.212),(.223,.146)][j]
        pot(x,y,0,[(0,.128),(.138,.214),(.287,.158)],26+j,6)
        for i in range(5):
            a=i*pi*.4
            u,v=cos(a),sin(a)
            loft([[(x+u*r+w*cos(t*pi*2/3),y+v*r+w*sin(t*pi*2/3),z) for t in range(3)] for r,w,z in [(.129,.088,.169),(.279,.007,.379)]],28)
        pot(x,y,.264,[(0,.116),(.112,.101),(.147,.039)],18,5)

def snag():
    for i in range(8):
        a=i*pi/4
        b=a+.771
        loft([[(r*w*cos(t),r*w*sin(t),z+(.19*sin(i*5) if z>2 else 0)) for t,r in [(a,.301),(a,.53),(b,.53),(b,.301)]] for z,w in [(0,1.274),(.614,1.034),(2.418,.766)]],17+i%2)
    rod((.298,0,1.131),(1.252,.054,1.889),.137,18,5)
    rod((-.258,0,.713),(-.899,-.141,1.428),.176,17,5)
    pot(0,0,.029,[(0,.391),(.127,.371)],16,8)
    for i in range(3):
        pot(.05+i*.163,-.414+.079*i,.731+.255*i,[(0,.151),(.108,.194)],19+i,6)


def berm():
    for i in range(6):
        x=(i-2.5)*.486
        y=.173*sin(i*2)
        pot(x,y,0,[(0,.496),(.169,.422),(.217+.11*(i%3),.109)],19+i%3,5)
    for i in range(9):
        x=(i-4)*.282
        z=.206+i%3*.086
        rod((x-.118,-.371,.094),(x+.109,-.173,z),.106,23+i%2)


def seedling():
    rod((0,0,.028),(.142,0,1.179),.051,18,5)
    pot(0,0,0,[(0,.184),(.079,.116)],17,6)
    for i in range(7):
        a=i*2.4
        z=.236+i*.128
        x=.124*z
        u,v=cos(a),sin(a)
        rod((x,0,z),(x+.279*u,.279*v,z+.162),.026,17,3)
        loft([[(x+u*r-v*t*w,v*r+u*t*w,z+h+d*w*.34) for t,d in [(1,0),(0,1),(-1,0),(0,-1)]] for r,w,h in [(.193,.023,.108),(.36,.165,.176),(.597,.012,.223)]],26+i%3)


items={
    chestnut:("Spreading chestnut","autumn canopy",(.761,2.412,.711),(-2.111,1.626,0,0)),
    stool:("Coppice stool","regrowing shoots",(.937,.862,.866),(2.16,1.548,0,0)),
    burs:("Split burs","chestnut fruit",None,(.363,-1.697,0,0)),
    snag:("Hollow snag","bracket rot",(.881,2.19,.874),(.275,.412,0,0)),
    berm:("Leaf berm","wind pile",None,(-2.134,-1.132,0,0)),
    seedling:("Copper sapling","young shoot",None,(2.311,-.852,0,0)),
}
route=[(-3.756,2.484),(3.413,2.484)]
