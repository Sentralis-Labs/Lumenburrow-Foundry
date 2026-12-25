"""Voxel Waterworks Equipment. Metered spout and inspection bays."""
from source.collision import box as proxy
from source.mesh import box, palette
theme=["voxel","desert","water"]
category="structure"
palette.extend("393137 64423a 955236 b96f41 db9249 edb666 ffe0a0 905039 123d4d 16637b 258fa1 73d7cc 57755a 88a04f b23e36 df5833".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)



title="Voxel Waterworks Equipment"


def tank():
    cell(-11,-7,0,22,14,2,18)
    for y in (-7,5):
        cell(-11,y,2,22,2,7,20)
        cell(-11,y,9,22,2,1,22)
    for x in (-11,9):
        cell(x,-5,2,2,10,8,19)
    for j in range(3):
        x=-9+6*j
        cell(x,-5,2,5,10,5,24+j)
        if j<2:
            cell(x+5,-5,2,1,10,6,21)
    cell(8,-5,2,1,10,5,26)
    for x in (-9,-2,5):
        cell(x,-8,4,4,1,3,18)
        cell(x+1,-9,5,2,1,1,25)


def spout():
    cell(-6,-4,0,12,9,3,18)
    cell(-5,-3,3,10,7,13,20)
    for x in (-5,3):
        cell(x,-4,3,2,1,13,19)
    cell(-6,-4,16,12,9,2,22)
    cell(-4,-5,9,8,2,6,18)
    cell(-3,-9,10,6,4,1,24)
    for x in (-3,2):
        cell(x,-9,11,1,4,2,25)
    cell(-2,-10,11,4,5,1,26)
    cell(-2,-10,2,4,1,9,26)
    cell(-1,-11,3,1,1,7,27)
    cell(-5,-13,0,10,9,1,18)
    for x in (-5,4):
        cell(x,-13,1,1,8,2,21)
    cell(-4,-13,1,8,1,2,20)
    cell(-4,-12,1,8,7,1,26)


def screen():
    for x in (-8,6):
        cell(x,-4,0,2,8,2,18)
        cell(x,-1,2,2,2,10,17)
    for z in (2,10):
        cell(-6,-1,z,12,2,2,19)
    for x in range(-6,6,2):
        cell(x,-1,4,1,1,6,24)
    cell(-7,-2,3,14,1,1,21)
    cell(-7,-2,10,14,1,1,21)
    for x in (-6,3):
        cell(x,-3,3,2,1,2,16)


def winch():
    for x in (-7,5):
        cell(x,-5,0,2,10,2,18)
        cell(x,-1,2,2,2,7,17)
        cell(x,-1,11,2,2,2,17)
    cell(-5,2,1,10,2,2,19)
    cell(-8,-1,9,3,2,2,16)
    cell(5,-1,9,5,2,2,16)
    for x in (-5,4):
        cell(x,-4,7,1,8,6,19)
        cell(x,-3,6,1,6,1,20)
        cell(x,-3,13,1,6,1,20)
    for i in range(4):
        cell(-4+2*i,-3,8,2,6,4,21+i%2)
        cell(-4+2*i,-2,7,2,4,1,21+i%2)
        cell(-4+2*i,-2,12,2,4,1,21+i%2)
    cell(9,-1,5,1,2,4,23)
    cell(10,-1,5,3,2,1,17)
    cell(-1,-4,3,1,1,7,21)
    cell(-2,-4,1,3,1,2,24)


def platform():
    for s in (-10,8):
        for y in (-7,5):
            cell(s,y,0,2,2,6,17)
        cell(s,-7,6,2,14,2,18)
    for i in range(8):
        cell(-12+i*3,-7,8,3,14,2,19+i%2)
    for x in (-10,8):
        cell(x,5,10,2,2,3,17)
        cell(x,5,14,2,2,3,17)
    for z in (13,17):
        cell(-11,5,z,22,2,1,21)
    for j in range(4):
        cell(-5,-15+j*2,0,10,2,2+j*2,18+j%2)


def overflow():
    cell(-10,-10,0,20,20,2,17)
    cell(-8,-8,2,16,16,3,25)
    for x in (-10,8):
        cell(x,-10,2,2,20,5,19)
    for y in (-10,8):
        cell(-8,y,2,16,2,5,20)
    for i in range(3):
        s=6-i
        cell(-s,-s,5+i*3,2*s,2*s,2,21)
        cell(-s+1,-s+1,7+i*3,2*s-2,2*s-2,1,26)
        cell(-2,-s-1,5+i*3,4,1,3,27)
    cell(-2,-8,5,4,1,1,26)
    cell(-2,-2,14,4,4,2,27)


items={
    tank:("Settling tank","three chambers",(2.75,1.25,1.75),(-2.672,2.316,0,0)),
    spout:("Distribution spout","stepped flow",None,(2.463,2.847,0,0)),
    screen:("Grit screen","bar screen",(2,1.5,.5),(-2.318,.196,0,0)),
    winch:("Service winch","hoist drum",(1.839,1.58,1.003),(2.604,-.139,0,0)),
    platform:("Access platform","four steps",None,(-2.591,-2.103,0,180)),
    overflow:("Overflow reservoir","cascade",(2.5,.875,2.5),(2.338,-2.556,0,0)),
}
proxies={"spout":[proxy(0,1.125,0,1.5,2.25,1.125),proxy(0,.188,1.125,1.25,.376,1)],
         "platform":[proxy(0,.625,0,3,1.25,1.75)]+[proxy(0,(j+1)/8,(14-j*2)/8,1.25,(j+1)/4,.25) for j in range(4)]}
route=[(0,3.862),(0,-3.871)]
