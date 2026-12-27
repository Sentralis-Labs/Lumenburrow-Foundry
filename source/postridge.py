from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("252937 404956 757e83 d65b26 d6a470 f0d9ab fceaca 14413c 24614a 72a060 bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["voxel","expedition","scenery"]
category = "structure"


title = "Voxel Ridge Route Markers"


def cube(x,y,z,w,d,h,c):
    box((x+w*.5)/8,(y+d*.5)/8,(z+h*.5)/8,w/8,d/8,h/8,c)


def stake(h):
    cube(-2,-2,0,4,4,2,17)
    cube(-1,-1,2,2,2,2,18)
    cube(-1,-1,4,2,2,2,19)
    cube(-1,-1,6,2,2,h-6,18)


def fork():
    stake(19)
    for i in (0,1):
        x=-4-i
        z=10+5*i
        cube(x,-2,z,9,1,3,24)
        for j in range(3):
            cube(5+j if not i else -6-j,-2,z-1+j,1,1,5-j*2,19)
        cube(-2,-3,z+1,4,1,1,22)


def cairn():
    cube(-4,-3,0,8,6,2,17)
    cube(-3,-2,2,6,4,2,18)
    cube(-2,-2,4,5,4,2,16)
    cube(-2,-1,6,4,2,2,18)
    cube(-1,-1,8,2,2,5,19)
    cube(1,-1,11,3,1,2,22)


def blaze():
    cube(-3,-2,0,6,4,1,16)
    cube(-2,-1,1,4,2,12,23)
    cube(-3,-2,13,6,4,1,18)
    for i in range(3):
        cube(-2,-2,3+3*i,4,1,1,19)
        cube(-1,-2,4+3*i,2,1,1,22)


def drum():
    stake(9)
    cube(-3,-3,9,6,6,1,16)
    cube(-2,-2,10,4,4,5,19)
    for i in (-3,2):
        for j in (-3,2):
            cube(i,j,10,1,1,5,17)
    cube(-3,-3,15,6,6,1,16)
    cube(-1,-1,16,2,2,1,22)


def cross():
    stake(10)
    cube(-4,-1,12,8,2,2,23)
    cube(-1,-3,10,2,6,2,24)
    for x in (-6,4):
        cube(x,-1,12,2,2,2,19)
    for y in (-5,3):
        cube(-1,y,10,2,2,2,22)
    cube(-2,-2,14,4,4,2,19)


def flag():
    stake(21)
    for i in range(4):
        cube(1+i*2,-1,13+i,2,1,8-i*2,19 if i%2==0 else 22)
    cube(-2,-2,21,4,4,2,16)


def board():
    for x in (-6,4):
        cube(x,-2,0,2,4,2,17)
        cube(x,-1,2,2,2,12,23)
    cube(-7,-2,6,14,1,8,18)
    cube(-6,-3,7,12,1,6,22)
    for i in range(5):
        cube(-5+i*2,-4,8+i%3,2,1,2,24 if i<4 else 19)
    cube(-8,-3,14,16,5,1,23)


def snow():
    cube(-3,-3,0,6,6,1,17)
    for i in range(9):
        cube(-1,-1,1+i*2,2,2,2,19 if i%2 else 22)
        if i%2:
            cube(-2,-1,1+i*2,1,2,1,16)
    cube(-3,-1,19,6,2,2,19)
    cube(-1,-1,21,2,2,1,19)


items = {
    fork: ("Two way ridge arrows","fork",(0.5,2.375,0.5),(-4.5,2.89,0,0)),
    cairn: ("Summit pennant cairn","summit",(1,1.25,0.75),(-1.5,2.89,0,0)),
    blaze: ("Triple trail blaze","trail",(0.62,1.75,0.5),(1.5,2.89,0,0)),
    drum: ("Beacon drum post","light",(0.72,2,0.72),(4.5,2.89,0,0)),
    cross: ("Cardinal arms","direction",(0.5,2,0.5),(-4.5,-2.89,0,0)),
    flag: ("Peak wind flag","pennant",(0.5,2.875,0.5),(-1.5,-2.89,0,0)),
    board: ("Trailhead route board","map",(1.75,1.875,0.5),(1.5,-2.89,0,0)),
    snow: ("Snow depth staff","measure",(0.5,2.75,0.5),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
