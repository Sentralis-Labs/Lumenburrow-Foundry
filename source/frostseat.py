"""Voxel Frost Court Furniture. Gilded ice on a 125 mm grid."""
from source.collision import box as proxy
from source.mesh import box, palette
theme=["voxel","ice","palace"]
category="furniture"
palette.extend("192551 2a4175 39629f 4486b8 55a6cc 71c8e0 a6edf0 e7faf3 644193 9959bd cfa4f9 176583 31cece dba147 f4d975 fcffbc".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)




title="Voxel Frost Court Furniture"


def throne():
    cell(-6,-5,0,12,10,1,17)
    cell(-5,-4,1,10,8,3,19)
    cell(-5,-4,4,10,6,1,25)
    cell(-5,2,4,10,2,10,20)
    for i in range(-4,5):
        h=6-abs(i)
        cell(i,2,14,1,2,h,21+abs(i)%3)
        cell(i,1,7+abs(i),1,1,6-abs(i),24+abs(i)%3)
    for s in (-5,4):
        cell(s,-4,5,1,6,2,22)
        cell(s,-4,7,1,6,1,29)
        cell(s,-4,8,1,1,1,31)


def scepter():
    cell(-4,-4,0,8,8,1,16)
    cell(-3,-3,1,6,6,1,19)
    cell(-2,-2,2,4,4,4,21)
    cell(-3,-3,6,6,6,1,30)
    cell(-1,-1,7,2,2,9,29)
    cell(-3,-1,16,6,2,1,30)
    for s in (-3,2):
        cell(s,-1,17,1,2,3,29)
    for i,w in enumerate([1,2,2,1]):
        cell(-w,-1,17+i,2*w,2,1,25+i%2)


def harp():
    cell(-7,-3,0,14,6,1,17)
    cell(-6,-2,1,12,4,2,19)
    cell(4,-1,3,2,2,14,20)
    cell(4,-2,17,2,4,1,30)
    for i in range(5):
        x=-6+2*i
        cell(x,-1,3+2*i,2,2,2,21)
        if i: cell(x,-1,2+2*i,1,2,1,19)
        cell(x,0,5+2*i,1,1,8-i,30)
        cell(x,-1,13+i,2,2,1,24)
        if i<4: cell(x+1,-1,14+i,1,2,1,24)
    cell(3,-1,16,1,2,1,24)


def bench():
    for x in (-7,4):
        cell(x,-3,0,3,6,1,17)
        cell(x+1,-2,1,1,4,2,20)
        cell(x,-3,3,3,6,1,22)
    cell(-8,-3,4,16,6,1,19)
    for i in range(4):
        cell(-8+i*4,-2,5,4,4,1,24+i%2)


def fountain():
    cell(-8,-8,0,16,16,2,18)
    cell(-7,-7,2,14,14,1,27)
    for i in (-8,7):
        cell(i,-8,2,1,16,2,22)
        cell(-7,i,2,14,1,2,22)
    cell(-2,-2,3,4,4,6,20)
    cell(-5,-5,9,10,10,1,23)
    cell(-4,-4,10,8,8,1,28)
    for i in (-4,0,3):
        for j in (-5,4): cell(i,j,5+i%3,1,1,4-i%3,21+i%3)
    cell(-2,-2,11,4,4,2,17)
    cell(-1,-1,13,2,2,4,28)
    cell(0,-1,17,1,1,2,22)


def brazier():
    for i in (-3,2):
        for j in (-3,2):
            cell(i,j,0,1,1,6,16)
    cell(-3,-3,6,6,6,2,29)
    cell(-4,-4,8,8,8,1,30)
    for i in range(-2,3):
        h=5-abs(i)+i%2
        cell(i,-1,9,1,3,h,27+i%2)
        cell(i,0,9+h,1,1,1+i%3,22)
    cell(-1,-2,9,2,1,3,21)


items={
    throne:("Shard throne","violet inlay",(1.5,2.5,1.25),(-2.75,2,.25,0)),
    scepter:("Scepter dais","gold claws",(1,2.625,1),(2.5,2,.25,0)),
    harp:("Crystal harp","five strings",(1.75,2.25,.75),(-2.75,0,.25,0)),
    bench:("Audience bench","velvet pads",(2,.75,.75),(-2.75,-2,.25,0)),
    fountain:("Frozen fountain","icicles",(2,2.375,2),(2.75,0,.25,0)),
    brazier:("Cold flame","blue fire",(1,2.125,1),(2.75,-2,.25,0)),
}
route_height=1.18
route=[(0,5.274),(0,-2.21)]
