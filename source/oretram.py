"""Voxel Ore Tram. Integer cell extents on a sixteenth-meter forge grid."""
from source.collision import box as proxy
from source.mesh import box, palette

title = "Voxel Ore Tram"
theme = ["voxel","forge","railway"]
category = "structure"
palette.extend("292338 48394e 72556a 957387 354c63 5690a0 94d5cf bd4830 ff8126 ffe06a 733c36 a86040 e49650".split())


def block(x,y,z,w,d,h,c):
    box((2*x+w)/32,(2*y+d)/32,(2*z+h)/32,w/16,d/16,h/16,c)


def track():
    for x in (-13,-5,3,11):
        block(x,-12,0,4,24,2,26)
    for y in (-9,7):
        block(-16,y,2,32,2,2,21)
        for x in (-12,-4,4,12):
            block(x,y-1,2,2,1,1,20)
            block(x,y+2,2,2,1,1,20)


def bogie():
    for x in (-10,10):
        block(x-1,-10,2,2,20,2,16)
        for y in (-10,6):
            block(x-3,y,1,6,4,4,20)
            block(x-2,y,0,4,4,6,20)
            block(x-1,y-1,2,2,6,2,28)
    block(-16,-11,6,32,22,2,26)
    for y in (-12,10):
        block(-16,y,6,32,2,2,17)
    for x in (-16,13):
        block(x,-6,8,3,12,4,20)
        block(x,-3,12,3,6,13,21)
        block(x,-4,21,3,8,6,20)
        block(x-1,-2,22,5,4,4,27)
        block(x-2 if x<0 else x+4,-1,23,1,2,2,28)


def hopper():
    block(-12,-10,0,24,20,2,17)
    for x in (-12,10):
        block(x,-10,2,2,20,14,18)
    for y in (-10,8):
        block(-10,y,2,20,2,14,27)
        edge=-11 if y<0 else 10
        for x in (-10,-2,6):
            block(x,edge,2,4,1,12,26)
            for z in (3,11):
                block(x+1,edge+(-1 if edge<0 else 1), z,2,1,2,22)
        block(-12,edge,14,24,1,2,28)
        block(-12,edge,0,24,1,2,20)
    for x in (-10,8):
        block(x,-8,14,2,16,2,28)


def stop():
    block(-5,-12,0,10,24,2,16)
    for y in (-10,6):
        block(0,y,2,4,4,12,20)
        for j in range(3):
            block(j*2-5,y,2+3*j,4,4,4,21)
    block(-4,-13,10,5,26,6,26)
    for i in range(6):
        block(-5,-12+i*4,11,1,4,4,25 if i%2 else 23)


def beacon():
    block(-5,-5,0,10,10,3,17)
    block(-3,-3,3,6,6,6,20)
    block(-2,-2,9,4,4,26,26)
    for z in (10,19,28):
        block(-3,-3,z,6,6,2,28)
    block(-6,-4,33,12,8,14,16)
    for z,c in [(35,22),(41,23)]:
        block(-3,-5,z,6,10,4,c)
        block(-4,-6,z+4,8,12,1,21)
    block(-7,-5,47,14,10,2,20)


def bunker():
    block(-17,-10,0,34,20,3,17)
    for x in (-17,14):
        block(x,-10,3,3,20,10,20)
    for y in (-10,8):
        block(-14,y,3,28,2,10,18)
        for i in range(7):
            block(-14+4*i,y,11,4,2,2,24 if i%2 else 16)
    for x in (-12,-4,4):
        for y in (-7,0):
            h=4+((x+y)%5)
            block(x,y,3,8,7,h,17)
            block(x+1,y+1,3+h,5,4,3,21)
            block(x+2,y+1,6+h,2,3,1,22)


items={
    track: ("Sleeper track","rail segment",(2,.25,1.5),[(x,0,0,0) for x in (-4,-2,0,2,4)]),
    bogie: ("Tram underframe","wheels bearings",None,[(x,0,.25,0) for x in (-2.5,0)]),
    hopper: ("Tipping hopper","ore vessel",None,[(x,0,1.25,0) for x in (-2.5,0)]),
    stop: ("Buffer stop","track terminal",(.625,1,1.5),(5.3125,0,0,0)),
    beacon: ("Block signal","trackside lamp",(.625,3.0625,.625),(3,1.75,0,0)),
    bunker: ("Receiving bunker","ore stockpile",(2.125,.8125,1.25),(0,-1.625,0,0)),
}
proxies={"bogie":[proxy(0,.25,0,2,.5,1.5)]+[proxy(s*.90625,1.09375,0,.1875,1.1875,.5) for s in (-1,1)]}
route=[(-5,-3),(5,-3)]
