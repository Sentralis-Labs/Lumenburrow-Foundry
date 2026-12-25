"""Voxel Ice Palace. A frost court on an eighth metre grid."""
from source.collision import box as proxy
from source.mesh import box, palette
theme=["voxel","ice","palace"]
category="structure"
palette.extend("192551 2a4175 39629f 4486b8 55a6cc 71c8e0 a6edf0 e7faf3 644193 9959bd cfa4f9 176583 31cece dba147 f4d975 fcffbc".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)




title="Voxel Ice Palace"


def arch():
    for s in (-1,1):
        def block(x,y,z,w,d,h,c):
            cell(x if s>0 else -x-w,y,z,w,d,h,c)
        block(8,-3,0,4,6,3,17)
        block(8,-2,3,4,4,16,20)
        block(9,-3,4,2,1,13,22)
        block(7,-3,19,5,6,2,23)
        block(6,-2,21,6,4,2,20)
        block(4,-2,23,8,4,2,21)
        block(2,-2,25,10,4,2,22)
        block(0,-2,27,12,4,2,23)


def entry():
    arch()
    for s in (-1,1):
        x=10 if s>0 else -11
        cell(x,-1,31,1,2,3,21)
        cell(x-1,-2,29,3,4,2,19)
        cell(x,-4,8,1,1,1,30)
        cell(x,-4,11,1,1,2,30)
        cell(x-1,-4,9,3,1,2,29)
    for i,w in enumerate([1,2,3,2,1]):
        cell(-w,-4,26+i,2*w,2,1,28 if i%2 else 27)


def wall():
    cell(-12,-2,0,24,4,25,20)
    for i in range(6):
        x=-12+4*i
        cell(x,-3,0,4,1,20+(i%3)*2,19+i%3)
        cell(x,-4,1,4,1,2,17)
        cell(x+1,-4,6+i%3,2,1,10,22)
        cell(x,-2,25,4,4,2+i%2,21)
        cell(x,-2,27+i%2,4,4,1,23)


def window():
    arch()
    cell(-8,0,0,16,1,19,17)
    cell(-8,-2,0,16,2,4,19)
    cell(-8,-3,4,16,3,1,23)
    for i in range(4):
        w=7-i*2
        cell(-w,0,19+i*2,2*w,1,2,17)
    for i in range(7):
        h=18-abs(i-3)*2
        cell(-7+i*2,-1,5,2,1,h,24+abs(i-3)%3)
    for x in (-5,-3,-1,1,3,5):
        cell(x,-2,5,1,1,17-abs(x),22)


def spire():
    for z,w,h,c in [(0,6,3,16),(3,5,3,18),(6,4,19,20),(25,5,2,22),(27,6,2,23),(29,4,4,18),(33,3,4,19),(37,2,4,21),(41,1,4,23)]:
        cell(-w,-w,z,w*2,w*2,h,c)
    for s in (-1,1):
        cell(-1,4 if s>0 else -5,7,2,1,17,22)
        cell(4 if s>0 else -5,-1,7,1,2,17,22)


def mosaic():
    cell(-12,-12,0,24,24,1,18)
    for y in range(-3,3):
        for x in range(-3,3):
            i=int(abs(x+.5)+abs(y+.5))
            cell(4*x,4*y,1,4,4,1,[17,28,22,19,18,21][i])


items={
    entry:("Jewel gate","stepped crest",None,(0,-3.5,.25,0)),
    arch:("Ice arcade","open bay",None,[(x,-3.5,.25,0) for x in (-3,3)]),
    wall:("Glacier wall","blue fins",(3,3.625,.75),[(x,3.5,.25,0) for x in (-3,3)]),
    window:("Violet lancet","ice ribs",(3,3.625,.75),(0,3.5,.25,0)),
    spire:("Frost spire","stepped finial",(1.5,5.625,1.5),[(x,y,0,0) for x in (-5.25,5.25) for y in (-3.5,3.5)]),
    mosaic:("Ice medallion","diamond inlay",(3,.25,3),[(x,y,0,0) for x in (-3,0,3) for y in (-1.5,1.5)]),
}
proxies={n:[proxy(1.25*s,1.1875,0,.5,2.375,.75) for s in (-1,1)]+[proxy(0,3,0,3,1.25,.75)] for n in ("arch","entry")}
route_height=1.18
route=[(0,5.274),(0,-2.21)]
