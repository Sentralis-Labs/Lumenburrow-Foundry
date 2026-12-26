"""Voxel Construction Machines. One unit equals 125 mm. Front is negative Y."""
from source.mesh import box,palette
from source.collision import box as proxy
palette.extend("191927 30303f 46566b 647c88 84989b b5c6bf f7eed8 fffff2 1f495a 217988 7fcfcc ba392d f26428 e99416 ffc532 ffe579".split())
theme=["voxel","industrial","construction"]


def block(x,y,z,w,d,h,c):
    box(x/8,y/8,(z+h/2)/8,w/8,d/8,h/8,c)


title="Voxel Construction Machines"
category="vehicle"


def cabin(x,y,z):
    block(x,y,z,10,10,4,29)
    block(x,y,z+4,10,10,7,24)
    block(x,y-5,z+5,8,1,5,26)
    for s in (-1,1):
        block(x+5*s,y,z+5,1,8,5,25)
        block(x+5*s,y+2,z+5,1,1,5,17)
        block(x+3*s,y-5,z+1,2,1,2,23)
    block(x,y,z+11,12,12,2,30)
    block(x+3,y+3,z+13,2,2,2,28)


def wheels(*axles):
    for y in axles:
        block(0,y,3,14,3,2,18)
        for s in (-1,1):
            block(7*s,y,0,4,5,8,16)
            block(7*s,y,2,4,8,4,16)
            block(9*s,y,2,1,4,4,19)
            block(9.5*s,y,3,1,2,2,30)


def tracks():
    block(0,0,3,16,21,4,18)
    for s in (-1,1):
        block(7*s,0,0,5,20,7,16)
        block(7*s,0,1,5,23,5,17)
        for y in (-8,-4,0,4,8):
            block(9.5*s,y,2,1,3,3,19)
            block(7*s,y,6,5,2,2,18)


def tipper():
    wheels(-10,2,11)
    block(0,0,5,13,30,4,18)
    cabin(0,-10,9)
    block(0,5,9,18,20,2,29)
    for s in (-1,1):
        block(8*s,5,11,2,20,7,30)
        for y in (-3,2,7,12):
            block(9*s,y,11,1,2,7,29)
    block(0,-4,11,16,2,10,29)
    block(0,14,11,16,2,7,30)
    block(0,5,11,12,15,4,19)
    block(-1,3,15,9,9,3,20)
    block(2,8,15,6,4,2,18)


def lifter():
    wheels(-5,5)
    block(0,0,5,14,17,4,30)
    cabin(0,1,9)
    block(0,8,7,14,4,6,28)
    for s in (-1,1):
        block(s*5,-9,2,2,2,22,18)
        block(s*5,-14,1,2,12,1,20)
    for z in (3,12,22):
        block(0,-9,z,10,2,2,17)


def dozer():
    tracks()
    block(0,-1,7,12,21,5,29)
    cabin(0,4,12)
    block(0,-7,12,10,9,4,30)
    for z in (12,14):
        block(0,-12,z,8,1,1,17)
    for s in (-1,1):
        block(6*s,-10,5,2,9,3,19)
        block(11*s,-15,1,2,6,9,29)
    block(0,-14,1,22,3,10,30)
    block(0,-16,1,23,3,2,19)


def digger():
    tracks()
    block(0,1,7,10,12,3,19)
    block(0,2,10,17,18,4,30)
    cabin(-4,0,14)
    block(4,7,14,8,7,5,28)
    for j in range(5):
        block(4,-3-3*j,14+j*3,4,6,5,30)
    for j in range(4):
        block(4,-18-j*2,25-j*4,3,5,6,29)
    block(4,-25,6,8,4,9,18)
    block(4,-22,6,8,7,2,19)
    for x in (1,4,7):
        block(x,-18,6,2,3,1,21)


def roller():
    wheels(7)
    block(0,4,5,14,15,5,28)
    cabin(0,6,10)
    for s in (-1,1):
        block(8*s,-6,4,2,14,3,30)
        block(9*s,-10,4,1,3,3,17)
    block(0,-10,0,14,6,11,19)
    block(0,-10,2,14,10,7,20)
    block(0,-10,4,14,12,3,21)
    block(0,-4,9,11,6,3,29)


def pump():
    wheels(-11,4,12)
    block(0,0,6,14,32,4,18)
    cabin(0,-11,10)
    block(0,6,10,15,18,4,28)
    for s in (-1,1):
        block(6*s,6,14,2,14,3,22)
    block(0,11,14,8,7,6,17)
    block(0,3,20,4,20,3,28)
    block(0,-2,25,4,29,2,22)
    block(0,10,23,4,4,2,28)
    block(0,-4,27,3,25,3,28)
    block(0,8,27,3,15,2,17)
    block(0,15,17,2,2,10,16)


items={
    tipper:("Rubble tipper","dump truck",(2.375,2.75,3.91),(-5,4.45,0,0)),
    lifter:("Site forklift","fork lift",None,(0,4.45,0,0)),
    digger:("Crawler excavator","track bucket",None,(5,4.45,0,0)),
    dozer:("Blade bulldozer","blade crawler",None,(-5,-3.4,0,0)),
    roller:("Single drum roller","road compactor",None,(0,-3.4,0,0)),
    pump:("Concrete boom truck","pump boom",(2.375,3.75,4),(5,-3.4,0,0)),
}
proxies={
    "lifter":[proxy(0,1.5,0,2.375,3,2.5)]+[proxy(s*.625,.1875,1.875,.25,.125,1.25) for s in (-1,1)],
    "digger":[proxy(0,1.8125,0,2.5,3.625,2.875),proxy(.5,2.3125,2.34,1,3.125,1.96)],
    "dozer":[proxy(0,1.6875,0,2.5,3.375,2.875),proxy(0,.75,1.91,3,1.25,.74)],
    "roller":[proxy(0,1.5625,-.54,2.375,3.125,1.9),proxy(0,.6875,1.25,2.25,1.375,1.5)],
}
route=[(-7.162,0),(7.162,0)]
