from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","airship","harbor"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


palette.extend("573846 854435 b86944 dea451 ffe598".split())

title="Voxel Sky Harbor"
category="structure"


def deck():
    cell(-12,-12,0,24,24,1,32)
    for j in range(8):cell(-12,-12+3*j,1,24,3,1,34+j%2)


def rail(x):
    for y in (-11,0,9):
        cell(x,y,2,2,2,8,32)
        cell(x,y,10,2,2,1,26)
    cell(x,-9,8,2,9,1,33)
    cell(x,2,8,2,7,1,33)


def crossing():
    deck()
    for x in (-11,9):
        for y in (-11,9):
            cell(x,y,2,2,2,3,17)
            cell(x,y,5,2,2,1,30)


def gangway():
    deck()
    for x in (-12,10):rail(x)


def archway():
    deck()
    for x in (-11,9):
        cell(x,-2,2,2,4,13,27)
        cell(x,-2,17,2,4,3,27)
        cell(x,-3,15,2,6,2,26)
    cell(-12,-2,20,24,4,2,28)
    cell(-6,-3,22,12,6,2,26)
    for x in range(-5,6,2):cell(x,-4,23,1,1,1,27)


def mast():
    deck()
    rail(-12)
    cell(8,-2,2,4,4,4,27)
    cell(9,-1,6,2,2,21,17)
    for i in range(4):
        cell(9,1+i*2,22-i//2,2,2,4-i//2,24 if i%2 else 21)
    cell(9,-1,27,2,2,2,26)


def goods():
    deck()
    for x,y,h in [(6,3,6),(5,-6,4),(-12,-10,7)]:
        for offset,width in [(0,1),(2,2),(5,1)]:cell(x+offset,y,2,width,6,h,33)
        for dx in (1,4):cell(x+dx,y-1,2,1,7,h+1,26)
    cell(7,4,9,4,4,4,23)


def beacon():
    deck()
    for x in (-12,7):
        cell(x,4,2,5,5,3,17)
        for j in range(4):cell(x+1,5,5+j*3,3,3,3,23 if j%2 else 21)
        cell(x,4,17,5,5,1,27)
        cell(x+1,5,18,3,3,4,30)
        cell(x,4,22,5,5,1,27)
        cell(x+1,5,23,3,3,1,28)


items={
    crossing:("Four way landing","dock",None,(-3,2.718,0,0)),
    gangway:("Twin rail gangway","bridge",None,(0,2.718,0,0)),
    archway:("Boarding arch","entry",None,(3,2.718,0,0)),
    mast:("Windsock platform","wind",None,(-3,-2.718,0,0)),
    goods:("Freight landing","cargo",None,(0,-2.718,0,0)),
    beacon:("Guiding lights","signal",None,(3,-2.718,0,0)),
}


def bounds(x,y,z,w,d,h):
    return proxy((2*x+w)/16,(2*z+h)/16,-(2*y+d)/16,w/8,h/8,d/8)


floor=bounds(-12,-12,0,24,24,2)
proxies={
    "crossing":[floor]+[bounds(x,y,2,2,2,4) for x in (-11,9) for y in (-11,9)],
    "gangway":[floor]+[bounds(x,-11,2,2,22,9) for x in (-12,10)],
    "archway":[floor,bounds(-12,-2,20,24,4,4)]+[bounds(x,-2,2,2,4,18) for x in (-11,9)],
    "mast":[floor,bounds(-12,-11,2,2,22,9),bounds(8,-2,2,4,4,27)],
    "goods":[floor]+[bounds(x,y-1,2,6,7,h) for x,y,h in [(6,3,11),(5,-6,5),(-12,-10,8)]],
    "beacon":[floor]+[bounds(x,4,2,5,5,22) for x in (-12,7)],
}
route=[(-5.82,0),(5.82,0)]
