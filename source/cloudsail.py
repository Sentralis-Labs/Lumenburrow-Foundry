from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","airship","harbor"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


palette.extend("573846 854435 b86944 dea451 ffe598".split())

title="Voxel Airship Fleet"
category="vehicle"


def hull(w,length,c):
    cell(1-w,1-length,0,2*w-2,2*length-2,2,32)
    cell(-w,-length,2,2*w,2*length,2,c)
    cell(1-w,-length-1,3,w*2-2,1,2,26)
    for x in (-w,w-1):
        cell(x,-length,4,1,2*length,1,33)
        for y in range(1-length,length,4):cell(x,y,5,1,2,1,26)


def envelope(x,z,r,d,c):
    for j in range(-2,3):
        w=r-max(0,abs(j)*2-1)
        cell(x-w,-d+abs(j),z+2*j,2*w,2*d-2*abs(j),2,c if j else 21)
    for s in (-1,1):
        cell(x-r+2,-d-2 if s<0 else d,z-1,2*r-4,2,4,c)


def parcel():
    hull(4,8,23)
    for x in (-3,2):
        for y in (-5,4):cell(x,y,4,1,1,7,17)
    envelope(0,14,6,10,24)
    cell(-1,12,14,2,3,6,23)
    cell(-4,12,13,8,3,1,23)


def ferry():
    hull(5,10,28)
    cell(-4,-8,4,8,16,4,21)
    for x in (-5,4):
        for y in (-7,-3,1,5):cell(x,y,6,1,2,2,27)
    cell(-5,-9,8,10,18,1,26)
    for x in (-7,7):
        cell(-8 if x<0 else 5,-2,7,3,4,1,18)
        envelope(x,12,4,8,29)


def cutter():
    hull(3,9,25)
    cell(-1,-2,4,2,2,16,32)
    for j in range(5):
        w=7-j
        cell(-w,-3,9+2*j,2*w,1,2,21 if j%2 else 24)
    cell(-1,0,17,2,6,2,26)
    for x in (-11,3):cell(x,-1,3,8,4,1,26)


def balloon():
    hull(4,4,34)
    for x in (-3,2):
        for y in (-3,2):cell(x,y,4,1,1,7,33)
    for j,r in enumerate([4,6,7,8,8,7,6,4]):
        cell(-r,-r,11+2*j,2*r,2*r,2,[25,26,21,24][j%4])
    cell(-2,-2,27,4,4,1,26)


def prop(x,y,z):
    cell(x-1,y,z-1,2,3,2,17)
    cell(x-1,y-1,z,2,1,5,21)
    cell(x-1,y-1,z-5,2,1,5,25)


def tug():
    hull(5,6,26)
    cell(-3,-3,4,6,6,5,27)
    cell(-4,-4,9,8,8,1,23)
    for x in (-9,9):
        cell(x-2,-1,5,4,5,4,34)
        cell(-7 if x<0 else 3,0,6,4,2,2,18)
        prop(x,-3,7)


def crane():
    hull(4,10,18)
    cell(-3,3,4,6,5,5,24)
    cell(-1,-3,4,2,2,11,26)
    cell(-1,-14,14,2,11,2,25)
    cell(0,-14,8,1,1,6,16)
    cell(-1,-15,6,3,3,2,34)
    for x in (-6,6):
        cell(-7 if x<0 else 4,1,2,3,3,2,18)
        cell(x-1,2,4,2,2,7,17)
        cell(x-4,0,11,8,6,1,30)


items={
    parcel:("Post blimp","mail",(1.128,2.392,2.385),(-3.863,3.111,0,0)),
    ferry:("Twin gasbag ferry","passenger",(2.384,2.076,2.548),(0,3.111,0,0)),
    cutter:("Cloud cutter","sail",(1.211,2.007,2.235),(3.863,3.111,0,0)),
    balloon:("Striped hot air balloon","basket",(1.57,3.084,1.571),(-3.863,-3.111,0,0)),
    tug:("Twin prop tug","towing",(2.41,1.297,1.478),(0,-3.111,0,0)),
    crane:("Salvage sky crane","freight",(1.591,1.75,2.497),(3.863,-3.111,0,0)),
}
route=[(-5.721,0),(5.721,0)]
