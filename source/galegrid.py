from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","offshore","wind"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)



def bounds(x,y,z,w,d,h):
    return proxy((2*x+w)/16,(2*z+h)/16,-(2*y+d)/16,w/8,h/8,d/8)

title="Voxel Offshore Wind Farm"
category="structure"


def footing():
    cell(-4,-4,0,8,8,3,17)
    cell(-3,-3,3,6,6,4,25)
    cell(-3,-3,9,6,6,2,25)
    cell(-3,-3,7,6,6,2,26)
    cell(-6,-6,11,12,12,2,18)


def turbine():
    footing()
    cell(-2,-2,13,4,4,12,21)
    cell(-1,-1,25,2,2,12,20)
    cell(-2,-3,36,4,6,4,21)
    cell(-2,5,36,4,1,4,21)
    cell(-2,3,36,4,2,4,24)
    cell(-1,-6,37,2,4,2,17)
    cell(-2,-7,36,4,2,4,28)
    cell(-1,-8,37,2,1,2,26)
    cell(-1,-6,40,2,1,8,29)
    cell(-1,-6,48,2,1,2,24)
    for j in range(5):
        for s in (-1,1):
            x=j*2+1 if s>0 else -3-j*2
            cell(x,-6,35-j,2,1,2,24 if j==4 else 29)


def vertical():
    footing()
    cell(-1,-1,13,2,2,19,18)
    for z in (17,30):cell(-7,-1,z,14,2,1,19)
    for x in (-7,5):
        cell(x,-2,17,2,4,5,21)
        cell(x,-2,27,2,4,2,21)
        cell(x,-2,30,2,4,1,21)
        cell(x,-2,22,2,4,5,29)
        cell(x,-2,29,2,4,1,26)
    cell(-2,-2,32,4,4,2,24)


def deck():
    for x in (-9,6):
        for y in (-7,4):
            cell(x,y,0,3,3,7,17)
            cell(x,y,10,3,3,1,17)
            cell(x,y,7,3,3,3,26)
    cell(-10,-8,11,20,16,2,19)


def substation():
    deck()
    cell(-8,-5,13,16,10,4,21)
    cell(-8,-5,18,16,10,1,21)
    cell(-8,-5,17,16,10,1,28)
    cell(-9,-6,19,18,12,1,17)
    for x in (-6,-2,2,6):
        cell(x,-1,20,1,2,4,18)
        for z in (21,23):cell(x-1,-1,z,3,2,1,29)
    cell(-3,-6,13,5,1,5,27)


def landing():
    deck()
    for x in (-10,9):
        for y in (-8,-1,6):cell(x,y,13,1,2,4,25)
        cell(x,-8,17,1,16,1,26)
    for x in (-8,5):cell(x,-9,8,3,1,5,16)
    for y in (-4,0,4):cell(-3,y,13,6,1,1,21)


def relay():
    footing()
    cell(-2,-2,13,4,4,6,27)
    for j in range(4):
        cell(-1,-1,19+4*j,2,2,4,21 if j%2 else 24)
        cell(-5,-1,19+4*j,10,1,1,18)
        for x in (-5,4):cell(x,-1,18+4*j,1,2,3,29)
    cell(-1,-1,35,2,2,2,26)


def buoy():
    cell(-3,-3,0,6,6,2,17)
    cell(-1,-1,2,2,2,5,18)
    cell(-4,-4,7,8,8,3,25)
    cell(-3,-3,10,6,6,2,26)
    for x in (-2,1):cell(x,-1,12,1,2,5,24)
    cell(-2,-2,17,4,4,1,16)
    cell(-1,-1,18,2,2,2,30)


items={
    turbine:("Three blade turbine","rotor",None,(-3.18,2.416,0,0)),
    vertical:("Vertical axis turbine","vertical",None,(0,2.416,0,0)),
    substation:("Export substation","station",(2.164,2.445,1.672),(3.18,2.416,0,0)),
    landing:("Transfer landing","pier",None,(-3.18,-2.416,0,0)),
    relay:("Weather relay mast","radio",None,(0,-2.416,0,0)),
    buoy:("Wave sensor buoy","buoy",(.776,2.23,.776),(3.18,-2.416,0,0)),
}
base=bounds(-4,-4,0,8,8,13)
proxies={
    "turbine":[base,bounds(-2,-2,13,4,4,27),bounds(-11,-7,31,22,2,19)],
    "vertical":[base,bounds(-7,-2,13,14,4,21)],
    "relay":[base,bounds(-3,-2,13,6,4,24)],
    "landing":[bounds(-10,-8,11,20,16,2)]+[bounds(x,-8,13,1,16,5) for x in (-10,9)]+[bounds(x,y,0,3,3,11) for x in (-9,6) for y in (-7,4)],
}
route=[(-5.285,0),(5.285,0)]
