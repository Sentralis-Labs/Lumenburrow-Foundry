"""Voxel Sunken City. Three metre tiles, 375 mm path surface."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","sunken","salvage"]
palette.extend("111e37 1e3352 304f6e 467184 84a5ab 184553 167072 20a594 69e6c8 a8ffed 963658 e55562 ff9666 ffc356 dacc94 fceac1".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Sunken City"
category="structure"


def coral(x,y,z,c):
    cell(x,y,z,1,2,6,c)
    cell(x-1,y,z+2,1,1,1,c)
    cell(x+1,y,z+2,1,1,1,c)
    cell(x-1,y,z+3,1,1,2,c+1)
    cell(x+1,y,z+3,1,1,4,c+1)
    cell(x,y,z+6,1,2,1,c+2)


def arch():
    for x in (-12,8):
        cell(x,-3,0,4,6,18,18)
        for j in range(4):
            cell(x,-4,4*j,4,1,3,19+j%2)
        cell(x,-4,16,4,8,2,22)
    cell(-12,-3,18,24,6,3,19)
    cell(-10,-2,21,20,4,2,18)
    for i in (-8,-4,0,4,8):
        cell(i-1,-4,18,2,1,3,24)
    coral(6,0,23,26)
    coral(-5,-1,23,22)


def wall():
    cell(-12,-3,0,24,6,3,17)
    for i,h in enumerate((15,13,10,6,9,17)):
        x=-12+i*4
        cell(x,-2,3,4,4,h,18+i%2)
        cell(x,-3,h+3,4,6,2,20)
        for j in range(h//4):
            cell(x+1,-3,4+4*j,2,1,2,21+j%3)
    coral(1,0,11,26)
    coral(-10,-1,20,22)


def path():
    cell(-12,-12,0,24,24,2,17)
    for i in range(6):
        cell(-6,i*4-12,2,12,4,1,19+i%2)
        for x in (-12,6):
            cell(x,i*4-12,2,6,4,1,21+i%2)
    for x,y in [(-10,-8),(-8,4),(8,7),(9,-3)]:
        coral(x,y,3,26 if x<0 else 22)


def mosaic():
    cell(-12,-12,0,24,24,2,16)
    for i in range(12):
        w=abs(2*i-11)
        cell(-w,2*i-12,2,2*w,2,1,18+i%2)
        for x in (-12,w):
            cell(x,2*i-12,2,12-w,2,1,23 if i%3 else 24)


def wreck():
    cell(-12,-12,0,24,24,2,18)
    for i in range(8):
        cell(-12,i*3-12,2,24,3,1,19+i%2)
    for x in (-11,7):
        cell(x,-10,3,4,20,2,17)
        for i,h in enumerate((4,8,11,6)):
            cell(x,-9+5*i,5,4,3,h,21)
            cell(x+1,-9+5*i,h+5,2,2,1,24)
    coral(-9,6,12,26)


def statue():
    cell(-12,-6,0,24,12,2,17)
    cell(-10,-5,2,20,10,2,18)
    cell(-6,-4,4,12,8,3,20)
    cell(-4,-3,7,8,6,9,21)
    cell(-6,-4,16,12,8,8,22)
    for s in (-1,1):
        cell(s*3-1,-5,19,2,1,2,25)
        cell(s*5-1,-4,24,2,8,3,23)
        cell(s*6-2,-2,10,4,4,4,22)
        cell(-8 if s<0 else 6,-2,14,2,4,5,23)
    cell(-2,-5,17,4,1,1,16)
    for i in range(3):
        cell(-1,-4,8+i*3,2,1,2,29)
    coral(-9,-3,4,26)


items={
    arch:("Tidal arch","coral doorway",None,(-3,2.42,0,0)),
    wall:("Broken colonnade","ruin wall",(3,1.97,.672),(0,2.42,0,0)),
    statue:("Reef sentinel","idol statue",None,(3,2.42,0,0)),
    path:("Coral path","branch floor",None,(-3,-2.42,0,0)),
    mosaic:("Current mosaic","zigzag floor",(3,.375,3),(0,-2.42,0,0)),
    wreck:("Fallen arcade","broken walkway",None,(3,-2.42,0,0)),
}
proxies={
    "arch":[proxy(s*1.25,1.125,0,.5,2.25,.875) for s in (-1,1)]+[proxy(0,2.5625,0,3,.625,.75)],
    "statue":[proxy(0,.25,0,3,.5,1.5),proxy(0,1.8125,0,1.625,2.625,1)],
    "path":[proxy(0,.1875,0,3,.375,3)]+[proxy((x+.5)/8,.8125,-(y+1)/8,.375,.875,.25) for x,y in [(-10,-8),(-8,4),(8,7),(9,-3)]],
    "wreck":[proxy(0,.1875,0,3,.375,3)]+[proxy(s*1.125,.5,0,.5,.25,2.5) for s in (-1,1)]+[proxy(s*1.125,(5+h/2)/8,(7.5-i*5)/8,.5,h/8,.375) for s in (-1,1) for i,h in enumerate((4,8,11,6))],
}
route=[(-5.846,0),(5.892,0)]
