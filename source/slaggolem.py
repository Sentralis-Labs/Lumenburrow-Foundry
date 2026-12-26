"""Voxel Magma Constructs. Six static wardens built on an eighth metre grid."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","lava","sanctum"]
palette.extend("16142a 28233d 3f3853 615576 948393 522334 932a30 c94027 e7551a ff9424 ffc940 fff38b 213456 346479 43afa1 84efe5".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Magma Constructs"
category="animal"


def guard():
    for x in (-5,1):
        cell(x,-3,0,4,6,2,16)
        cell(x,-2,2,4,4,4,18)
        cell(x,-2,6,4,4,1,24)
    cell(-6,-3,7,12,6,7,18)
    for x in (-10,6):
        cell(x,-3,11,4,6,5,19)
        cell(x,-2,8,4,4,3,23)
        cell(x,-4,4,4,7,4,17)
        cell(x+1,-1,16,2,2,3,25)
    cell(-3,-2,14,6,4,5,16)
    cell(-2,-3,16,4,1,1,26)
    for i,w in enumerate([1,2,3,2,1]):
        cell(-w,-4,8+i,w*2,1,1,24+i%3)


def crab():
    cell(-5,-3,3,10,7,4,18)
    cell(-4,-2,7,8,5,2,22)
    for x in (-7,5):
        for y in (-2,0,2):
            cell(x,y,0,2,1,5,17)
        cell(x,-5,4,2,3,2,24)
        cell(x-1,-7,3,4,2,4,19)
        for u in (-1,2):
            cell(x+u,-10,4,1,3,2,25)
    for x in (-3,1):
        cell(x,-4,5,2,1,1,27)


def wyrm():
    for i in range(4):
        cell(-5+i,-4+i,i*2,10-i*2,9-i*2,2,18 if i%2==0 else 22)
    cell(-2,1,8,4,3,6,17)
    cell(-3,-2,14,6,6,4,19)
    cell(-2,-5,14,4,3,2,18)
    cell(-1,-6,14,2,1,1,24)
    for x in (-3,2):
        cell(x,-3,16,1,1,1,26)
        cell(x,2,18,1,2,3,25)
        for i in range(3):
            cell(-4-i if x<0 else 2,1,8+i*2,2+i,2,2,23+i)


def tortoise():
    for x in (-5,2):
        for y in (-5,2):
            cell(x,y,0,3,3,3,18)
    cell(-5,-5,3,10,10,2,24)
    cell(-6,-5,5,12,10,2,16)
    for i in range(3):
        cell(-5+i,-4+i,7+i*2,10-2*i,8-2*i,2,18+i%2)
    cell(-2,-9,3,4,4,4,19)
    for x in (-2,1):
        cell(x,-10,5,1,1,1,26)
    for y in (-1,2):
        cell(-1,y,13 if y<0 else 11,2,1,3,25)


def watcher():
    for z,w,h,c in [(0,4,2,17),(2,2,3,23),(5,1,3,25),(8,3,2,18),(10,5,6,17),(16,3,2,18)]:
        cell(-w,-w,z,w*2,w*2,h,c)
    cell(-3,-6,11,6,1,4,25)
    cell(-1,-7,11,2,1,4,16)
    for i in range(4):
        for x in (-7-i,5+i):
            cell(x,-1,12+i*2,2,2,3,19 if i<3 else 26)


def hound():
    for x in (-3,1):
        for y in (-5,3):
            cell(x,y,0,2,3,2,16)
            cell(x,y+1,2,2,2,4,19)
    cell(-3,-4,6,6,10,4,17)
    cell(-3,-5,7,6,1,4,24)
    cell(-3,-9,8,6,4,5,18)
    cell(-2,-12,8,4,3,2,16)
    for x in (-3,2):
        cell(x,-10,11,1,1,1,26)
        cell(x,-7,13,1,2,3,17)
    for i in range(4):
        cell(-1,6+2*i,8+i,2,2,2,22+i)
        cell(-1,-3+2*i,10,2,1,4-i,25-i)


items={
    guard:("Forge sentinel","iron fists",(2,2.25,.75),(-4,2,0,0)),
    crab:("Pincer scuttler","fork claws",(1.75,.94,1.5),(0,2,0,0)),
    wyrm:("Coiled fire wyrm","flared hood",(1.25,2.25,1.25),(4,2,0,0)),
    tortoise:("Kiln tortoise","shell vents",(1.5,1.5,1.75),(-4,-2.5,0,0)),
    watcher:("Watcher flame","single eye",(1.25,2,1.25),(0,-2.5,0,0)),
    hound:("Cinder hound","spine ridge",(.75,1.5,2),(4,-2.5,0,0)),
}
route=[(-5.81,0),(5.804,0)]
