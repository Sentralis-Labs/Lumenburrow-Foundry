"""Voxel Cliff Monastery. Boardwalks and shrines on a common grid."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","mountain","monastery"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Cliff Monastery"
category="structure"


def floor():
    cell(-12,-12,0,24,24,2,17)
    for x in range(6):
        for y in range(4):
            cell(x*4-12,y*6-12,2,4,6,1,19 if (x+y)%3 else 20)


def roof(y,z,d):
    for i in range(3):
        cell(i-12,y-d+i,z+i*2,24-2*i,d*2-i*2,2,27+i%2)
    cell(-11,y-1,z+6,22,2,1,26)
    for x in (-12,10):
        cell(x,y-d,z+2,2,2*d,2,28)
        cell(x,y-1,z+4,2,2,4,25)


def gate():
    floor()
    for x in (-11,8):
        cell(x,-2,3,3,4,20,23)
        cell(x-1,-3,3,5,6,4,17)
        cell(x-1,-3,20,5,6,2,26)
    cell(-12,-2,22,24,4,2,22)
    roof(0,24,6)
    cell(-3,-3,21,6,1,5,25)
    cell(-1,-4,22,2,1,3,22)


def bell():
    floor()
    for x in (-10,8):
        cell(x,5,3,2,4,21,22)
        cell(x-1,5,3,4,5,4,18)
    roof(7,23,5)
    cell(-1,6,18,2,2,5,16)
    cell(-3,4,10,6,6,9,25)
    cell(-4,3,8,8,8,2,26)
    cell(-1,6,6,2,2,2,16)
    cell(-3,3,14,6,1,1,22)


def flags():
    floor()
    for x in (-11,10):
        cell(x,8,3,1,2,19,22)
        cell(x-1,8,19,3,2,2,26)
    cell(-11,8,17,22,1,1,16)
    for i in range(5):
        cell(-9+4*i,8,10+i%2,3,1,7-i%2,(23,25,28,19,21)[i])
        cell(-8+4*i,7,12+i%2,1,1,3,26)
    cell(-12,7,3,24,4,4,18)


def bridge():
    floor()
    for y in (-11,9):
        for x in (-11,-1,9):
            cell(x,y,3,2,2,10,22)
            cell(x,y,13,2,2,2,26)
        cell(-12,y,10,24,2,2,24)
        for i in range(6):
            cell(i*4-11,y,5,3,2,1,23)
            cell(i*4-10,y,6,1,2,4,23)


def lamps():
    floor()
    for x,y in [(-9,-9),(9,9),(-9,9),(9,-9)]:
        cell(x-2,y-2,3,4,4,2,17)
        cell(x-1,y-1,5,2,2,4,18)
        cell(x-2,y-2,9,4,4,1,16)
        cell(x-1,y-1,10,2,2,3,26)
        cell(x-2,y-2,13,4,4,1,27)
        cell(x-1,y-1,14,2,2,1,28)


def pool():
    floor()
    cell(-11,4,3,22,7,3,17)
    cell(-10,5,6,20,5,1,29)
    cell(4,8,7,4,3,5,18)
    cell(5,6,12,2,4,2,27)
    cell(5,5,7,2,1,6,30)
    for x in (-9,-4,1):
        cell(x,6,7,3,3,1,28)
        cell(x+1,7,8,1,1,1,31)


items={
    gate:("Prayer gate","temple arch",None,(-3,2.54,0,0)),
    bell:("Bronze bell pavilion","gabled tower",None,(0,2.54,0,0)),
    flags:("Votive banners","flag court",None,(3,2.54,0,0)),
    bridge:("Vermilion crossing","rail bridge",None,(-3,-2.54,0,0)),
    lamps:("Lantern plaza","corner lights",None,(0,-2.54,0,0)),
    pool:("Lotus basin","flowing spring",None,(3,-2.54,0,0)),
}
proxies={f.__name__:[proxy(0,.1875,0,3,.375,3)] for f in items}
for s in (-1,1):
    proxies["gate"].append(proxy(s*1.1875,1.5625,0,.625,2.375,.625))
    proxies["bell"].append(proxy(s*1.125,1.625,-.875,.4375,2.5,.5))
    proxies["bridge"].append(proxy(0,1.0625,s*1.25,3,1.375,.25))
    for t in (-1,1):
        proxies["lamps"].append(proxy(s*1.125,1.125,t*1.125,.5,1.5,.5))
proxies["gate"].append(proxy(0,3.25,0,3,1,1.25))
proxies["bell"] += [proxy(0,3.25,-.875,3,.75,1.25),proxy(0,1.5625,-.875,1,1.625,1)]
proxies["flags"].append(proxy(0,1.375,-1.0625,3,2,.375))
proxies["pool"] += [proxy(0,.625,-.9375,2.75,.5,.875),proxy(.75,1.3125,-1.0625,.5,.875,.625)]
route=[(-5.662,0),(5.714,0)]
