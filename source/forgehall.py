"""Modular Voxel Forge Hall. Integer cell extents on a sixteenth-meter forge grid."""
from source.collision import box as proxy
from source.mesh import box, palette

title = "Modular Voxel Forge Hall"
theme = ["voxel","forge","volcanic"]
category = "structure"
palette.extend("292338 48394e 72556a 957387 354c63 5690a0 94d5cf bd4830 ff8126 ffe06a 733c36 a86040 e49650".split())


def block(x,y,z,w,d,h,c):
    box((2*x+w)/32,(2*y+d)/32,(2*z+h)/32,w/16,d/16,h/16,c)


def wall():
    block(-24,-4,0,48,8,5,16)
    for j in range(5):
        cuts=[-24,-8,8,24] if j%2==0 else [-24,-16,0,16,24]
        for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
            block(a,-3,5+j*7,b-a,6,7,17+(i+j)%2)
            block(a+1,-4,6+j*7,b-a-2,1,5,18+(i+j)%2)
    block(-24,-4,40,48,8,8,26)
    for x in (-21,15):
        block(x,-5,38,6,10,10,20)
        block(x+2,-6,41,2,1,3,22)


def bay():
    for s in (-1,1):
        x=-24 if s<0 else 14
        for i in range(5):
            block(x,-4,7*i,10,8,7,17+i%2)
        block(x,-5,0,10,10,4,20)
        block(x,-5,31,10,10,4,20)
        for j in range(3):
            w=13+3*j
            block(-24 if s<0 else 24-w,-4,35+3*j,w,8,3,18+j%2)
    block(-24,-4,44,48,8,4,16)
    block(-5,-5,40,10,10,8,20)
    block(-2,-6,42,4,1,4,24)


def window():
    block(-24,-4,0,48,8,13,17)
    for i in range(4):
        block(-23+i*12,-5,2,10,1,9,18)
    block(-24,-5,13,48,10,3,20)
    for x in (-24,17):
        block(x,-4,16,7,8,26,26)
    block(-24,-4,42,48,8,6,26)
    for x in range(-17,17,2):
        block(x,-1,16,2,2,26,23 if x%4==1 else 24)
    for x in (-17,-9,-1,7,15):
        block(x,-3,16,2,6,26,20)
    for z in (18,31,39):
        block(-17,-3,z,34,6,2,16)
    block(-5,-4,24,10,8,8,20)
    block(-3,-5,26,6,1,4,25)


def brace():
    block(-4,-4,0,8,8,48,26)
    for z in (0,7,33,43):
        block(-5,-5,z,10,10,5,20)
        block(-2,-6,z+1,4,1,3,22)
    for i in range(7):
        block(-7-i*2,-2,27+i*2,4,4,4,27)
        block(-2,-7-i*2,27+i*2,4,4,4,27)
    block(-20,-3,41,17,6,4,26)
    block(-3,-20,41,6,17,4,26)


def grate():
    block(-24,-24,0,48,48,1,16)
    for i in range(10):
        block(-22,-20+i*4,1,44,2,1,23 if i%3 else 24)
        block(-20+i*4,-21,2,2,42,1,20)
    for s in (-1,1):
        block(-24,-24 if s<0 else 21,1,48,3,2,21)
        block(-24 if s<0 else 21,-21,1,3,42,2,21)
        for t in (-1,1):
            block(-21 if s<0 else 18,-21 if t<0 else 18,1,3,3,2,19)


def roof():
    for j in range(6):
        edge=24-j*3
        for side in (-1,1):
            x=-edge if side<0 else edge-3
            block(x,-edge,3*j,3,2*edge,4,20+j%2)
            block(3-edge,x,3*j,2*edge-6,3,4,20+j%2)
    for s in (-1,1):
        for t in (-1,1):
            block(s*7-1,t*7-1,18,2,2,9,26)
    block(-11,-11,26,22,22,2,16)
    block(-8,-8,28,16,16,2,20)
    block(-4,-4,30,8,8,2,21)


items={
    wall: ("Clinker wall","basalt courses",(3,3,.5),[(x,3.25,0,0) for x in (-3,3)]+[(-3,-3.25,0,180)]),
    window: ("Furnace window","hot glass",(3,3,.5),[(3,-3.25,0,180)]+[(s*4.75,y,0,s*90) for s in (-1,1) for y in (-1.5,1.5)]),
    bay: ("Arched bay","stepped doorway",None,[(0,-3.25,0,180),(0,3.25,0,0)]),
    brace: ("Braced corner","roof support",(.5,3,.5),[(4.75,3.25,0,0),(-4.75,3.25,0,90),(-4.75,-3.25,0,180),(4.75,-3.25,0,-90)]),
    grate: ("Fire grate","floor grill",(3,.1875,3),[(x,y,0,0) for x in (-3,0,3) for y in (-1.5,1.5)]),
    roof: ("Smoke roof","open vent",None,[(x,1.5,3,0) for x in (-3,0,3)]),
}
proxies={"bay":[proxy(s*1.1875,1.09375,0,.625,2.1875,.5) for s in (-1,1)]+[proxy(0,2.59375,0,3,.8125,.5)]}
route_height=1.1
route=[(0,4.24),(0,-4.24)]
