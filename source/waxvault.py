"""Voxel Amber Hive. Three metre dungeon bays on a 125 mm grid."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","amber","hive"]
palette.extend("291629 472238 743438 ae4827 d9751c eba12c ffcd40 fff197 362444 5f345e 855177 b97a88 186069 3ca4a3 8adacc dbefe1".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Amber Hive"
category="structure"


def comb(x,y,z,c):
    for i,w,h in [(0,2,1),(1,3,1),(2,4,4),(6,3,1),(7,2,1)]:
        cell(x-w,y,z+i,2*w,1,h,21)
        if 0<i<7:
            cell(x-w+1,y-1,z+i,2*w-2,1,h,c)


def gate():
    for x in (-12,8):
        cell(x,-3,0,4,6,19,17)
        cell(x+1,-4,1,2,1,17,20)
        for i in range(3):
            cell(x,-5,3+i*5,4,1,2,22)
    cell(-12,-3,19,24,6,9,18)
    for x in (-8,0,8):
        comb(x,-4,19,23 if x==0 else 16)
    for x in (-11,-9,8,10):
        cell(x,-2,28,1,4,3,22)
    cell(-2,-2,28,4,4,2,21)


def wall():
    cell(-12,-1,0,24,3,24,17)
    for i in range(3):
        for j in range(3):
            comb(i*8-8,-2,j*8,[16,20,22][(i+j*2)%3])
    for x,h in [(-10,6),(-7,3),(0,4),(6,8),(9,4)]:
        cell(x,-4,24-h,1,1,h-1,22)
        cell(x-1,-4,22-h,3,1,2,23)


def bridge():
    cell(-12,-12,0,24,24,2,17)
    for i in range(6):
        cell(-9,-12+i*4,2,18,4,1,19+i%2)
    for x in (-12,9):
        cell(x,-12,2,3,24,2,21)
        for y in (-12,-2,8):
            cell(x,y,4,3,4,6,17)
            cell(x,y,10,3,4,2,23)
        for y in (-8,2):
            cell(x+1,y,7,1,6,2,22)


def floor():
    cell(-12,-12,0,24,24,2,18)
    for y,h in [(-12,1),(-11,1),(-10,1),(-9,1),(-8,1),(-7,1),(-6,1),(-5,11),(6,1),(7,1),(8,1),(9,1),(10,1),(11,1)]:
        w=min(10,15-abs(y))
        cell(-12,y,2,12-w,h,1,17)
        cell(w,y,2,12-w,h,1,17)
        cell(-w,y,2,2,h,1,22)
        cell(w-2,y,2,2,h,1,22)
        for k in range(h):
            cell(-w+2,y+k,2,2*w-4,1,1,19 if (y+k)%4 else 20)


def pool():
    cell(-12,-12,0,24,24,1,16)
    cell(-10,-10,1,20,20,1,21)
    for x in (-12,10):
        cell(x,-12,1,2,24,2,18)
        cell(-10,x,1,20,2,2,18)
    for x,y,r in [(1,4,3),(-5,-3,2),(6,-6,2),(-6,7,1)]:
        cell(x-r,y-r,2,2*r,2*r,1,22)
        cell(x-r,y-r,3,r,r,1,23)


def column():
    for z,r,h,c in [(0,6,2,16),(2,5,3,18),(5,4,11,17),(16,5,2,21),(18,4,7,18),(25,5,2,22),(27,6,2,17)]:
        cell(-r,-r,z,2*r,2*r,h,c)
    for x in (-5,4):
        cell(x,-2,6,1,4,8,22)
        cell(-2,x,6,4,1,8,23)
    comb(0,-5,17,16)


items={
    gate:("Royal wax gate","amber lintel",None,(0,-3.5,.375,0)),
    wall:("Brood wall","wax cells",(3,3,.625),[(-3,-3.5,.375,0),(3,-3.5,.375,0)]),
    bridge:("Honey bridge","low rails",None,(0,1.5,0,0)),
    floor:("Hex dais","amber inset",(3,.375,3),(0,-1.5,0,0)),
    pool:("Nectar pool","bubbles",(3,.375,3),[(x,1.5,0,0) for x in (-3,3)]),
    column:("Queen pillar","wax lamp",(1.5,3.625,1.5),[(x,-1.5,0,0) for x in (-3,3)]),
}
proxies={"gate":[proxy(s*1.25,1.1875,0,.5,2.375,.75) for s in (-1,1)]+[proxy(0,3.125,0,3,1.5,.75)],
         "bridge":[proxy(0,.1875,0,3,.375,3)]+[proxy(1.3125*s,.9375,0,.375,1.125,3) for s in (-1,1)]}
route_height=1.276
route=[(0,4.842),(0,-5.104)]
