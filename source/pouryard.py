"""Voxel Building Site Equipment. One block unit equals 125 mm."""
from source.mesh import box,palette
from source.collision import box as proxy
palette.extend("191927 30303f 46566b 647c88 84989b b5c6bf f7eed8 fffff2 1f495a 217988 7fcfcc ba392d f26428 e99416 ffc532 ffe579".split())
theme=["voxel","industrial","construction"]


def block(x,y,z,w,d,h,c):
    box(x/8,y/8,(z+h/2)/8,w/8,d/8,h/8,c)


title="Voxel Building Site Equipment"
category="structure"


def gantry():
    for s in (-1,1):
        block(s*14,0,0,4,12,2,18)
        block(s*14,0,2,3,3,24,30)
        for z in (3,6,9):
            block(s*14,0,z,4,4,1,16)
    block(0,0,26,34,4,3,29)
    block(0,0,29,35,5,1,30)
    block(-4,0,25,6,6,4,28)
    block(-4,0,22,1,1,3,16)
    block(-4,0,20,3,2,2,18)
    block(-6,0,20,1,2,3,18)


def mixer():
    for s in (-1,1):
        block(5*s,2,0,2,4,4,16)
        block(4*s,0,2,1,8,2,18)
        block(4*s,-3,0,1,2,3,18)
        block(4*s,0,4,1,2,6,18)
    block(0,0,9,11,2,1,17)
    block(0,2,6,7,6,7,29)
    block(0,-2,7,6,2,6,30)
    block(0,-4,8,5,2,4,28)
    block(0,-5.5,9,3,1,2,17)
    block(-6,0,8,2,5,3,28)


def forms():
    block(0,0,0,19,9,2,20)
    for s in (-1,1):
        block(0,5.5*s,0,21,1,4,29)
        block(10*s,0,0,1,10,4,29)
        for x in (-8,0,8):
            block(x,6.5*s,0,2,1,5,18)
    for i in range(7):
        block(3*i-9,0,2,1,9,1,18)
    for y in (-3,0,3):
        block(0,y,3,19,1,1,19)


def pallet():
    for x in (-6,0,6):
        block(x,0,0,2,11,1,29)
    block(0,0,1,15,11,1,30)
    for j in range(3):
        for i in range(2):
            for k in range(2):
                block((i-.5)*7,(k-.5)*5,2+j*2,7,5,2,22 if (j+i+k)%2 else 21)
    for x in (-4,4):
        block(x,0,8,1,10,1,28)
        for s in (-1,1):
            block(x,s*5,2,1,1,6,28)


def barrier():
    for s in (-1,1):
        block(7*s,0,0,3,7,1,16)
        block(7*s,0,1,2,2,10,18)
        block(7*s,0,11,2,2,2,30)
    for z in (3,8):
        block(0,-1,z,20,1,3,22)
        for j in range(4):
            for h in range(3):
                block(-9+j*5+h,-2,z+h,2,1,1,28)


def skip():
    block(0,0,0,15,11,2,18)
    for s in (-1,1):
        block(0,s*5,2,13,1,6,28)
        block(7*s,0,2,1,10,6,27)
        block(0,s*6,8,18,2,1,30)
        block(8*s,0,8,2,10,1,30)
        for x in (-5,0,5):
            block(x,s*6,2,1,1,6,27)
    for i,(x,y,h) in enumerate([(-4,-2,5),(2,-2,7),(4,2,6),(-2,2,8)]):
        block(x,y,2,5,4,h,19+i)


items={
    gantry:("Portable lifting gantry","hook frame",None,(0,2.27,0,0)),
    mixer:("Concrete drum mixer","cement drum",(1.64,1.625,1.288),(-3.864,2.27,0,0)),
    forms:("Slab formwork","rebar cage",(2.625,.5,1.625),(3.864,2.27,0,0)),
    pallet:("Cement bag pallet","sacks pallet",(1.875,1.125,1.375),(-3.864,-2.27,0,0)),
    barrier:("Hazard barricade","temporary fence",(2.5,1.625,.379),(0,-2.27,0,0)),
    skip:("Concrete rubble skip","debris container",(2.25,1.204,1.75),(3.864,-2.27,0,0)),
}
proxies={
    "gantry":[proxy(1.75*s,1.625,0,.5,3.25,.5) for s in (-1,1)]+[proxy(0,3.5,0,4.25,.5,.63),proxy(-.5625,2.875,0,.625,.75,.375)],
}
route=[(-5.74,0),(5.74,0)]
