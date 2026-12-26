from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","clockwork","belfry"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Clockwork Birds"
category="animal"


def feet(z):
    for x in (-2,1):
        cell(x,-2,0,1,4,1,25)
        cell(x,0,1,1,1,z-1,26)


def body(z,c):
    cell(-3,-3,z,6,7,5,c)
    cell(-2,-4,z+1,4,1,3,26)
    for x in (-4,3):
        cell(x,-2,z+1,1,4,3,27)
        cell(x,2,z,1,4,2,28)
    cell(-1,4,z+2,2,3,1,17)
    cell(-2,7,z+1,4,1,1,25)
    cell(-2,7,z+3,4,1,1,25)
    for x in (-2,1):cell(x,7,z+2,1,1,1,25)


def head(z,c,length):
    cell(-3,-5,z,6,5,5,c)
    for x in (-3,1):
        cell(x,-6,z+2,2,1,2,31)
        cell(x,-7,z+2,1,1,1,16)
    cell(-1,-5-length,z+1,2,length,1,26)


def cuckoo():
    feet(3)
    body(3,23)
    head(8,23,3)
    for x in (-2,1):cell(x,-2,13,1,4,1,24)
    cell(-2,4,7,4,3,1,23)


def heron():
    feet(8)
    body(8,21)
    cell(-1,-4,13,2,3,4,20)
    head(17,21,7)
    cell(-2,0,20,4,4,1,22)


def rooster():
    feet(4)
    body(4,28)
    head(9,27,2)
    for i in range(3):
        cell(-1,-5+i*2,14,2,1,3-i,24)
        cell(-2+i*2,4+i,5,1,2,6-i,23+i)
    cell(-1,-5,7,2,1,2,24)


def duck():
    feet(2)
    body(2,19)
    head(7,28,1)
    cell(-2,-10,8,4,4,1,25)
    cell(-3,-4,12,6,4,1,17)
    cell(-2,-4,13,4,3,2,18)


def peacock():
    feet(4)
    body(4,29)
    cell(-1,-3,9,2,2,2,27)
    head(11,28,2)
    for j in range(-4,5):
        x=2*j-1
        h=16-2*abs(j)
        cell(x,5,5,2,1,h,27+j%2)
        cell(x,4,h+2,2,1,3,26)
        cell(x,3,h+3,1,1,1,29)


def falcon():
    feet(3)
    body(3,18)
    head(8,21,2)
    cell(-1,-7,8,2,1,1,25)
    for j in range(4):
        for x in (3+j*2,-5-j*2):
            cell(x,-1,7+j,2,6-j,2,18+j%2)
            cell(x,5-j,7+j,2,3,1,17)


items={
    cuckoo:("Clock cuckoo","winding key",(.91,1.567,1.449),(-3.255,2.591,0,0)),
    heron:("Brass heron","long bill",(.904,2.707,1.307),(0,2.591,0,0)),
    rooster:("Alarm rooster","red crest",(.974,1.922,1.501),(3.255,2.591,0,0)),
    duck:("Top hat duck","flat bill",(.995,1.679,1.512),(-3.255,-2.591,0,0)),
    peacock:("Peacock chime","fan",(.986,1.982,1.418),(0,-2.591,0,0)),
    falcon:("Gear falcon","extended wings",(.982,1.488,1.459),(3.255,-2.591,0,0)),
}
route=[(-5.256,0),(5.28,0)]
