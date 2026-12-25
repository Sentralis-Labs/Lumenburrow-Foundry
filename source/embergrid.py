"""Embergrid. Integer cell extents on a sixteenth-meter forge grid."""
from source.mesh import box, palette

title = "Embergrid   /   Basalt forge"
theme = ["voxel","forge","volcanic"]
category = "structure"
palette.extend("292338 48394e 72556a 957387 354c63 5690a0 94d5cf bd4830 ff8126 ffe06a 733c36 a86040 e49650".split())


def block(x,y,z,w,d,h,c):
    box((2*x+w)/32,(2*y+d)/32,(2*z+h)/32,w/16,d/16,h/16,c)


def furnace():
    block(-13,-10,0,26,20,3,16)
    block(-12,-9,3,24,18,4,18)
    block(-10,-5,7,20,13,11,16)
    for x in (-12,6):
        for i in range(3):
            block(x,-9,7+i*4,6,17,4,17+(i+(x>0))%2)
    block(-13,-10,19,26,20,3,19)
    for i in range(3):
        block(-11+2*i,-8+2*i,22+3*i,22-4*i,16-4*i,3,18-i%2)
    block(-5,-4,31,10,8,7,17)
    block(-6,-5,38,12,10,2,19)
    block(-4,-3,40,8,6,1,16)
    block(-7,-13,6,14,8,2,16)
    block(-5,-12,8,10,7,1,23)
    for i,h in enumerate((4,7,3,8,5)):
        block(-5+2*i,-8,9,2,3,h,24)
        block(-5+2*i,-9,9,2,1,h-2,25)
    for x in (-11,8):
        block(x,-10,4,3,1,2,24)


def anvil():
    block(-6,-5,0,12,10,7,26)
    for z in (1,5):
        block(-7,-6,z,14,12,1,16)
    block(-7,-5,7,14,10,2,20)
    block(-4,-3,9,8,6,3,20)
    block(-6,-4,12,12,8,2,21)
    block(-9,-4,14,17,8,3,20)
    block(-9,-4,17,17,8,1,22)
    for i in range(3):
        block(8+i*3,-3+i,15+i,3,6-2*i,3-i,21)
    block(-2,-4,9,4,1,3,23)
    block(-1,-5,10,2,1,2,25)


def crucible():
    block(-4,-4,0,8,8,2,16)
    for i in range(3):
        block(-5-i,-5-i,2+i*3,10+i*2,10+i*2,3,17+i)
    block(-6,-6,11,12,12,1,24)
    for s in (-1,1):
        block(-7,6 if s>0 else -7,11,14,1,2,16)
        block(6 if s>0 else -7,-6,11,1,12,2,16)
        block(7 if s>0 else -10,-2,8,3,4,2,20)
    for x,y in [(-4,-2),(1,2),(2,-4)]:
        block(x,y,12,3,2,1,25)


def trough():
    for x in (-10,6):
        block(x,-6,0,4,12,4,17)
    block(-12,-5,3,24,10,4,26)
    for y in (-6,5):
        block(-12,y,4,24,1,7,27)
    for x in (-12,11):
        block(x,-5,7,1,10,4,28)
    block(-11,-5,7,22,10,2,21)
    for x in (-9,7):
        block(x,-7,4,2,14,8,20)
    for x,y in [(-6,-3),(-3,-1),(3,2)]:
        block(x,y,9,3,1,1,22)


def rack():
    for x in (-9,7):
        for y in (-5,3):
            block(x,y,0,2,2,22,20)
            block(x-1,y-1,22,4,4,2,28)
    for i,z in enumerate((2,10,18)):
        block(-10,-5,z,20,10,2,26)
        block(-10,-6,z,20,1,2,27)
        for j in range(3-i):
            x=-6+4*j
            block(x,-4,z+2,4,8,2,(19,28,21)[i])
            block(x+1,-3,z+4,2,6,1,(22,25,22)[i])


def sign():
    block(-9,-4,0,9,8,3,17)
    block(-6,-2,3,4,4,28,26)
    block(-8,-3,28,21,6,3,27)
    for z in (5,24,31):
        block(-7,-3,z,6,6,2,20)
    for x in (2,9):
        block(x,-1,23,1,2,5,19)
    block(0,-2,18,12,4,6,20)
    block(0,-3,18,3,6,6,22)
    block(10,-3,18,2,6,6,21)
    block(5,-1,11,2,2,7,28)
    block(4,-2,8,4,4,3,23)
    block(5,-3,20,2,1,2,25)


items = {
    furnace: ("Flame kiln","smelter fire",(1.5,2.32,1.12),(-1.52,1.04,0,0)),
    anvil: ("Horn anvil","smith tooling",(.94,1.12,.69),(-1.64,-.85,0,-12)),
    crucible: ("Melt pot","molten metal",(.85,.78,.85),(-2.93,.188,0,0)),
    trough: ("Quench bath","water tank",(1.5,.66,.76),(1.512,-.919,0,0)),
    rack: ("Ingot stand","metal storage",(1.2,1.5,.625),(1.28,1.43,0,0)),
    sign: ("Hammer sign","guild marker",None,(2.784,.382,0,0)),
}
route = [(0,2.4),(0,-2.7)]
