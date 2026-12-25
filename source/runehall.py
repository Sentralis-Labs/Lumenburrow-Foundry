"""Voxel Rune Archive. Three-metre bays on a 125 mm grid."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","fantasy","dungeon"]
category="structure"
palette.extend("191932 252347 403965 554e76 716487 9b8294 34515f 32747b 43aaa0 8de7c1 fff0b3 e9b45c b96343 904049 622e49 f28867".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


# Five-cell sigils shared with the companion pixel set.
signs=["01110 10001 10101 10001 01110","00100 01110 10101 00100 00100","10101 10101 11111 00100 00100"]


def sigil(x,y,z,i):
    cell(x-3,y,z-3,7,1,7,16)
    for row,pattern in enumerate(signs[i].split()):
        for col,mark in enumerate(pattern):
            if mark=="1": cell(x-2+col,y-1,z+2-row,1,1,1,[25,27,31][i])

title="Voxel Rune Archive"


def door():
    for x in (-12,7):
        cell(x,-2,3,5,4,14,18)
        cell(x,-2,19,5,4,4,18)
        cell(x,-3,0,5,6,3,20)
        cell(x+1,-3,3,3,1,14,17)
        cell(x+2,-4,4,1,1,12,24)
        cell(x,-3,17,5,6,2,27)
    cell(-7,-2,18,14,4,5,19)
    for x in (-7,5):
        cell(x,-2,16,2,4,2,18)
    cell(-12,-3,23,24,6,1,20)
    cell(-4,-3,18,8,1,5,17)
    sigil(0,-4,21,0)


def stacks():
    cell(-12,2,0,24,1,24,17)
    for x in (-12,10):
        cell(x,-3,0,2,5,24,19)
        for z in (1,21):
            cell(x,-4,z,2,1,1,27)
    for i in range(3):
        z=i*7
        cell(-10,-3,z,20,5,1,20)
        for j in range(6):
            x=j*3-9
            h=4+(j+i)%3
            c=[22,28,23,14,29,18][(i*2+j)%6]
            cell(x,-2,z+1,2,4,h,c)
            cell(x,-3,z+2,2,1,1,26 if j%2 else 27)
    cell(-10,-3,21,20,5,3,19)
    for j in range(5):
        cell(j*4-9,-4,22,2,1,1,25)


def index():
    cell(-12,1,0,24,2,24,18)
    for x in (-12,9):
        cell(x,-3,0,3,4,24,19)
    for j in range(4):
        for i in range(3):
            x=i*6-9
            z=j*4+1
            cell(x,-3,z,6,4,4,22+(i+j)%2)
            cell(x+1,-4,z+1,4,1,2,17)
            cell(x+2,-5,z+2,2,1,1,27)
    cell(-9,-4,0,18,5,1,17)
    cell(-9,-4,17,18,5,1,27)
    cell(-9,-2,18,18,3,6,19)
    sigil(0,-3,21,1)


def slab():
    cell(-12,-12,0,24,24,1,17)
    for i in range(4):
        for j in range(4):
            x,y=6*i-12,6*j-12
            if i in (0,3) and j in (0,3):
                cell(x,y,1,6,6,1,23)
            elif i in (0,3):
                cell(x,y,1,2,6,1,19)
                cell(x+2,y,1,2,6,1,24)
                cell(x+4,y,1,2,6,1,19)
            elif j in (0,3):
                cell(x,y,1,6,2,1,19)
                cell(x,y+2,1,6,2,1,24)
                cell(x,y+4,1,6,2,1,19)
            else:
                cell(x,y,1,6,6,1,18+(i+j)%2)


def beacon():
    cell(-3,-3,0,6,6,2,19)
    cell(-2,-2,2,4,4,1,27)
    cell(-1,-1,3,2,2,12,22)
    for z in (6,10,14):
        cell(-2,-2,z,4,4,1,23)
    cell(-3,-3,15,6,6,2,18)
    cell(-2,-2,17,4,4,5,25)
    for x in (-3,2):
        for y in (-3,2):
            cell(x,y,17,1,1,5,17)
    cell(-3,-3,22,6,6,1,27)
    cell(-2,-2,23,4,4,1,18)
    cell(-1,-1,24,2,2,2,24)


def seal():
    cell(-12,-2,0,24,5,24,17)
    for i in range(6):
        for j in range(3):
            cell(j*8-12,-3,i*4,8,1,4,18+(i+j)%2)
    for j in range(4):
        for x in (-11+j*2,9-j*2):
            cell(x,-4,2+j*2,2,1,20-j*4,22+j%2)
        for z in (2+j*2,21-j*2):
            cell(-9+j*2,-4,z,18-4*j,1,1,23+j%2)
    cell(-3,-4,9,6,1,6,17)
    sigil(0,-5,12,2)


items={
    door:("Eye gateway","stepped portal",None,(0,-3.5,.25,0)),
    stacks:("Tome stacks","gilt volumes",(3,3,.75),[(-3,3.5,.25,0),(3,3.5,.25,0)]),
    index:("Archive drawers","arrow index",(3,3,.88),[(-3,-3.5,.25,180),(3,-3.5,.25,180)]),
    slab:("Inlaid paving","teal waymarks",(3,.25,3),[(x,y,0,0) for x in (-3,0,3) for y in (-1.5,1.5)]),
    beacon:("Guide lantern","turquoise cage",(.75,3.25,.75),[(s*3.895,t*2.49,.25,0) for s in (-1,1) for t in (-1,1)]),
    seal:("Trident seal","concentric ward",(3,3,.875),(0,3.5,.25,0)),
}
proxies={"door":[proxy(s*1.1875,1.5,0,.625,3,.625) for s in (-1,1)]+[proxy(0,2.5,0,1.75,1,.625)]}
route_height=1.177
route=[(0,5.213),(0,-2.048)]
