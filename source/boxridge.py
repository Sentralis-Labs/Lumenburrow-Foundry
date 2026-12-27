from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("252937 404956 757e83 d65b26 d6a470 f0d9ab fceaca 14413c 24614a 72a060 bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["voxel","expedition","scenery"]
category = "structure"


title = "Voxel Expedition Field Supplies"


def cube(x,y,z,w,d,h,c):
    box((x+w*.5)/8,(y+d*.5)/8,(z+h*.5)/8,w/8,d/8,h/8,c)


def sled():
    for y in (-3,2):
        cube(-7,y,0,12,1,1,17)
        cube(5,y,1,2,1,1,18)
        cube(7,y,2,1,1,1,18)
    cube(-7,-3,1,12,6,1,23)
    cube(-6,-2,2,6,4,4,24)
    cube(-4,-3,2,1,1,5,19)
    cube(-4,-2,6,1,4,1,19)
    for y in (-2,0):
        cube(0,y,2,4,2,2,20)


def power():
    cube(-5,-3,0,10,6,1,16)
    for x in (-4,-1,2):
        cube(x,-2,1,2,4,5,24)
        cube(x,-2,6,2,4,1,18)
        cube(x,-3,4,1,1,1,19)
    for x in (-5,4):
        cube(x,-1,1,1,2,8,17)
    cube(-5,-1,9,10,2,1,17)


def cook():
    cube(-4,-4,0,8,8,2,17)
    cube(-2,-3,2,4,6,1,19)
    cube(-3,-2,3,6,4,4,18)
    for x in (-5,3):
        cube(x,-1,5,2,2,1,16)
    cube(-3,-2,7,6,4,1,7)
    cube(-1,-1,8,2,2,1,17)
    cube(-1,-5,0,2,1,1,19)


def packs():
    for x in (-5,1):
        cube(x,-2,0,4,4,6,23)
        cube(x,-3,1,4,1,2,25)
        cube(x+1,-3,4,2,1,1,19)
        cube(x,-2,6,4,4,1,24)
        cube(x+1,-1,7,2,2,1,17)
    cube(-1,1,1,2,1,4,16)
    cube(-6,2,5,12,1,1,20)


def lantern():
    cube(-3,-3,0,6,6,2,23)
    cube(-2,-2,2,4,4,4,22)
    for x in (-3,2):
        for y in (-3,2):
            cube(x,y,2,1,1,4,16)
    cube(-3,-3,6,6,6,1,24)
    for x in (-2,1):
        cube(x,-1,7,1,2,2,19)
    cube(-2,-1,9,4,2,1,19)


def roll():
    for x in (-4,2):
        cube(x,-3,0,2,6,1,18)
    cube(-5,-2,1,10,4,4,24)
    cube(-5,-3,2,10,1,2,25)
    cube(-5,2,2,10,1,2,25)
    for x in (-3,2):
        cube(x,-2,5,1,4,1,19)
        cube(x,-4,1,1,1,4,19)
        cube(x,-3,4,1,1,2,19)


def filter():
    cube(-5,-3,0,10,6,1,18)
    for x in (-4,1):
        cube(x,-2,1,3,4,6,30)
        cube(x,-2,7,3,4,1,16)
        cube(x+1,-1,8,1,2,2,7)
    cube(-3,-1,10,6,2,1,7)
    cube(-1,-2,10,2,1,1,19)
    cube(2,-4,2,1,2,1,7)


def repair():
    cube(-6,-3,0,12,6,2,23)
    cube(-6,2,2,12,1,5,24)
    for i in range(4):
        x=i*3-5
        cube(x,1,2,1,1,3,18)
        cube(x,1,5,2,1,1,19)
        cube(x,-2,2,2,2,1,7)
    cube(-1,-4,1,2,1,1,19)


items = {
    sled: ("Loaded supply sled","snow",(1.75,0.75,0.75),(-4.5,2.89,0,0)),
    power: ("Field power bank","energy",(1.25,1.25,0.75),(-1.5,2.89,0,0)),
    cook: ("Camp stove and pot","meal",(1,1,1),(1.5,2.89,0,0)),
    packs: ("Paired day packs","hiking",(1.25,1,0.75),(4.5,2.89,0,0)),
    lantern: ("Camp carry lamp","light",(0.75,1.25,0.75),(-4.5,-2.89,0,0)),
    roll: ("Strapped sleep roll","bedding",(1.25,0.75,0.75),(-1.5,-2.89,0,0)),
    filter: ("Twin canister filter","water",(1.25,1.375,0.75),(1.5,-2.89,0,0)),
    repair: ("Open field toolkit","tools",(1.5,0.875,0.75),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
