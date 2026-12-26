from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","winter","ski"]
palette.extend("202238 414259 63617c 91abc4 c9e6f6 f6fbff 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Snow Groomers and Sleds"
category="vehicle"


def cat(c):
    for x in (-9,4):
        cell(x,-12,0,5,24,5,16)
        for j in range(-11,12,3):
            cell(x-1 if x<0 else x+5,j,1,1,2,3,18)
    cell(-8,-11,4,16,22,3,c)
    cell(-7,-10,7,14,11,3,17)
    cell(-7,-10,10,14,11,6,27)
    cell(-6,-11,11,12,1,4,29)
    cell(-4,-12,11,3,1,4,30)
    cell(-8,-11,16,16,13,2,c)
    cell(-2,-6,18,4,3,1,26)
    for x in (-7,4):
        cell(x,-11,8,3,1,2,31)


def blade():
    cat(24)
    for x in (-6,4):cell(x,-16,2,2,5,2,18)
    cell(-13,-17,1,26,2,6,23)
    cell(-13,-18,1,26,1,2,19)
    for x in (-13,11):cell(x,-19,2,2,2,5,24)
    cell(-7,2,7,14,9,3,18)
    for x in (-6,-2,2):cell(x,3,10,2,7,1,16)


def tiller():
    cat(26)
    cell(-6,1,7,12,10,5,25)
    cell(-5,2,12,10,8,1,17)
    for x in (-7,5):cell(x,11,3,2,5,3,18)
    cell(-12,15,2,24,4,3,26)
    for x in range(-12,12,2):cell(x,16,0,1,4,2,17)


def shuttle():
    cat(28)
    cell(-8,1,7,16,13,2,28)
    cell(-8,1,9,16,13,5,19)
    for x in (-9,8):
        for y in (2,6,10):cell(x,y,10,1,3,4,27)
    cell(-9,1,14,18,14,2,21)
    cell(-3,14,8,6,1,7,17)


def runners(w,l):
    for x in (-w,w-1):
        cell(x,-l,0,1,2*l,1,18)
        cell(x,-l-1,1,1,2,1,18)
        cell(x,-l-2,2,1,2,1,19)
        for y in (3-l,l-3):cell(x,y,1,1,2,2,17)
    cell(-w,2-l,3,w*2,l*2-3,1,20)


def skidoo():
    runners(4,10)
    cell(-3,-7,4,6,13,3,23)
    cell(-3,-8,6,6,7,2,24)
    cell(-2,-9,6,4,1,1,31)
    cell(-3,-4,8,6,2,3,27)
    cell(-2,0,7,4,7,2,16)
    cell(-1,-1,7,2,2,4,18)
    cell(-5,-1,11,10,1,1,17)
    cell(-2,0,0,4,10,3,16)


def litter():
    runners(5,11)
    cell(-4,-9,4,8,19,1,24)
    for x in (-5,4):cell(x,-9,4,1,19,3,25)
    cell(-4,-9,5,8,4,2,21)
    for y in (-3,4):cell(-4,y,5,8,2,1,27)
    cell(-5,9,4,10,1,4,24)
    cell(-2,10,7,4,4,1,16)


def bob():
    runners(3,12)
    cell(-3,-11,4,6,22,2,28)
    cell(-2,-12,4,4,1,2,29)
    for x in (-3,2):cell(x,-9,6,1,19,2,29)
    for y in (-4,3):
        cell(-2,y,6,4,5,1,16)
        cell(-2,y+4,7,4,1,3,17)
    cell(-3,-10,6,6,5,3,26)


items={
    blade:("Wide blade snowplow","red scoop",(2.25,2.25,3.31),(-4.55,3.551,0,0)),
    tiller:("Corduroy groomer","rear comb",(2.25,2.25,3.441),(0,3.551,0,0)),
    shuttle:("Snowcat shuttle","passenger cab",(2.25,2.25,3.25),(4.55,3.551,0,0)),
    skidoo:("Trail snowmobile","handlebar",(.91,1.18,2.467),(-4.55,-3.551,0,0)),
    litter:("Patrol litter","rescue straps",(1.25,.817,2.571),(0,-3.551,0,0)),
    bob:("Tandem bobsled","racing shell",(.75,.967,2.854),(4.55,-3.551,0,0)),
}
route=[(-6.897,0),(6.858,0)]
