from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("172229 2b363d 475863 637681 8d9d9b bbc4b7 14342b 205746 33805b 69a05b 78523a a6734f cda477 b24b28 ef6628 ffab46".split())
category="structure"
theme=["voxel","supply","camp"]


title="Voxel Expedition Supply Caches"


def v(x,y,z,w,d,h,c):
    box((x+w/2)/8,(y+d/2)/8,(z+h/2)/8,w/8,d/8,h/8,c)


def chest(x,y,z):
    v(x,y,z,6,6,4,23)
    v(x,y,z+4,6,6,1,24)
    for u in (1,4):
        v(x+u,y-1,z+2,1,1,3,30)


def stack():
    v(-8,-5,0,16,10,2,26)
    for x in (-7,1):
        chest(x,-3,2)
    chest(-3,-3,7)
    for x in (-8,7):
        v(x,-4,2,1,8,7,27)


def shelf():
    for x in (-8,7):
        v(x,-5,0,1,10,18,26)
    for i in range(3):
        z=i*6
        v(-7,-4,z,14,8,1,27)
        for j in range(4-i):
            x=j*3-6
            v(x,-2,z+1,2,4,3,19)
            v(x,-2,z+4,2,4,1,30-i)


def high():
    for x in (-6,4):
        v(x,-4,0,2,8,1,18)
        v(x,-1,1,2,2,12,26)
        v(x-1,-2,8,4,4,1,20)
    v(-8,-4,13,16,8,2,27)
    for x in (-6,0):
        chest(x,-2,15)
    for i in range(4):
        v(-8,-4+i,20+i,16,2,1,22)
        v(-8,3-i,20+i,16,2,1,22)


def bulk():
    v(-5,-4,0,10,8,11,22)
    v(-6,-5,10,12,10,2,24)
    v(-3,-2,12,6,4,1,30)
    for z in (2,7):
        v(-6,-5,z,12,10,1,18)
    v(-2,-6,2,4,2,3,29)
    v(-3,-7,0,6,4,2,20)


def ice():
    v(-8,-4,0,16,8,7,19)
    for x in (-7,1):
        v(x,-5,1,6,1,5,21)
        v(x+1,-6,5,4,1,1,17)
    for i in range(3):
        v(-8+i,-4+i,7+i,16-i*2,8-i*2,1,21)
    v(-2,-5,7,4,1,2,30)


def trench():
    for i in range(3):
        for s in (-1,1):
            v(-9,4+i if s==1 else -6-i,0,18,2,6-i*2,18+i)
    v(-9,-5,0,18,10,1,17)
    for x in (-7,1):
        chest(x,-2,1)
    for x in (-9,7):
        v(x,-5,1,2,10,5,26)


def water():
    v(-7,-4,0,14,8,2,18)
    for x in (-6,1):
        v(x,-3,2,5,6,8,23)
        v(x+1,-3,10,3,6,1,24)
        v(x+1,-2,11,3,1,2,30)
        v(x+1,1,11,3,1,2,30)
        v(x+1,-2,13,3,4,1,30)
        v(x+2,-4,4,1,1,4,21)


def sack():
    for x in (-8,6):
        v(x,-5,0,2,10,2,17)
        v(x,-1,2,2,2,16,26)
    v(-9,-1,17,18,2,2,27)
    for x in (-4,3):
        v(x,-1,11,1,1,6,30)
        v(x-2,-2,5,5,5,6,24)
        v(x-1,-1,4,3,3,1,22)
        v(x-1,-2,10,3,4,2,28)


items={
    high:("Raised ration crib","posts",(1.91,2.721,.98),(-4.5,1.8,0,0)),
    shelf:("Canned food shelves","tins",(1.96,2.108,1.141),(-1.5,1.8,0,0)),
    water:("Paired water cans","handles",(1.72,1.58,.954),(1.5,1.8,0,0)),
    sack:("Hanging grain store","beam",(2.004,2.197,.946),(4.5,1.8,0,0)),
    stack:("Strapped supply stack","pallet",(1.957,1.287,1.161),(-4.5,-1.8,0,0)),
    bulk:("Dry ration dispenser","hopper",(1.397,1.469,1.302),(-1.5,-1.8,0,0)),
    ice:("Cold storage chest","ice",(1.933,1.144,.996),(1.5,-1.8,0,0)),
    trench:("Stone cache trench","buried",(2.171,.719,1.835),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
