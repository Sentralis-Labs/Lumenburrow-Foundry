"""Voxel Crypt Turntable. Four landing pads and one chamfered bridge."""
from source.collision import box as proxy
from source.mesh import box, palette

theme=["voxel","crypt","fantasy"]
category="structure"
palette.extend("191d31 2b2d45 484564 746381 806051 ae7956 d4a868 f3d898 125457 208682 55c9ad a2ffe2 8b3742 d05648 813f54 ea9e56".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/32,(2*y+d)/32,(2*z+h)/32,w/16,d/16,h/16,c)


def seal(x,y,z):
    for j,w in enumerate([1,2,3,2,1]):
        cell(x-w,y,z+j,2*w,1,1,27 if j==2 else 26)


title="Voxel Crypt Turntable"


def span():
    cell(-46,-10,0,92,20,2,17)
    for j in range(12):
        x=-48+8*j
        w=5 if j in (0,11) else 10
        cell(x,-w,2,8,2*w,2,20+j%2)
        cell(x,-2,4,8,4,1,25 if j%3 else 27)
    for y in (-10,8):
        cell(-40,y,4,80,2,1,23)
    for x in (-46,-44,-42,40,42,44):
        w=9-(abs(x+1)-41)//2
        for y in (-w,5):
            cell(x,y,2,2,w-5,2,22)


def hub():
    for j,w in enumerate([14,12,10,9]):
        cell(-w,-w,j*2,w*2,w*2,2,17+j)
    for s in (-1,1):
        for t in (-1,1):
            cell(9*s-2,9*t-2,3,4,4,2,25)
    cell(-5,-5,8,10,10,1,22)


def landing():
    cell(-12,-16,0,24,32,10,17)
    for i in range(3):
        for j in range(4):
            cell(i*8-12,j*8-16,10,8,8,3,20+(i+j)%2)
    for y in (-16,14):
        cell(-12,y,13,24,2,1,22)
    cell(-12,-5,13,24,10,1,24)
    for j in range(3):
        cell(-9+j*2,-j-1,14,2,j*2+2,1,26)


def gate():
    cell(-1,-14,0,2,28,3,18)
    cell(-1,-14,12,2,28,2,22)
    for j in range(7):
        cell(-1,-13+j*4,3,2,2,9,21)
    cell(-2,-4,4,4,8,8,16)
    for s in (-1,1):
        for j in range(5):
            w=1+min(j,4-j)
            cell(2 if s==1 else -3,-w,5+j,1,2*w,1,29)


def lever():
    cell(-6,-5,0,12,10,3,17)
    for y in (-4,2):
        cell(-4,y,3,8,2,6,21)
        cell(-2,y-1,5,4,4,3,23)
    for j in range(4):
        cell(-2+j*2,-2,6+j*3,3,4,4,18)
    cell(3,-5,17,6,10,4,25)
    cell(4,-6,18,4,12,2,27)


def lantern():
    cell(-5,-5,0,10,10,3,17)
    cell(-4,-4,3,8,8,9,20)
    cell(-5,-5,12,10,10,2,22)
    cell(-3,-3,14,6,6,8,27)
    for x in (-4,3):
        for y in (-4,3):
            cell(x,y,14,1,1,8,24)
    cell(-5,-5,22,10,10,2,17)
    cell(-3,-3,24,6,6,2,22)
    seal(0,-5,5)


pads=[(3.8125,0,0,0),(0,3.8125,0,90),(-3.8125,0,0,180),(0,-3.8125,0,-90)]
items={
    span:("Rotating causeway","bridge span",None,(0,0,.5625,0)),
    hub:("Pivot bearing","stepped hub",(1.625,.5625,1.625),(0,0,0,0)),
    landing:("Compass landing","approach arrow",(1.5,.875,2),pads),
    gate:("Drop grille","lane blocker",None,[(0,3.4375,.875,90),(0,-3.4375,.875,-90)]),
    lever:("Index lever","rotation handle",(.71,1.2,.625),(-4.4,1.4375,0,0)),
    lantern:("Signal post","path light",(.625,1.62,.625),[(x,y,0,0) for x in (-3.625,3.625) for y in (-1.375,1.375)]),
}
route=[(-4.8,0),(4.8,0)]
route_height=1.89
