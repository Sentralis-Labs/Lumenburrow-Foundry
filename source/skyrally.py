"""Balloon festival. Field and flight equipment on a 125 mm grid."""
from source.collision import box as proxy
from source.mesh import box, palette
theme=["voxel","flight","balloon"]
category="structure"
palette.extend("252043 3a3754 595079 9988a0 d4d0c8 fff5cb 692c32 9e4541 d47a43 f8b642 982542 e04543 ff8047 185774 258fa0 73d6bf".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)




title="Voxel Balloon Landing Field"


def balloon():
    cell(-5,-4,0,10,8,5,23)
    cell(-6,-5,5,12,10,1,24)
    for x in (-5,4):
        for y in (-4,3):
            cell(x,y,6,1,1,10,17)
    cell(-5,-4,14,10,8,1,17)
    cell(-5,-4,10,10,8,2,16)
    cell(-2,-1,12,4,2,3,28)
    for z,r,h,c in [(15,6,3,26),(18,8,3,27),(21,10,4,25),(25,12,4,27),(29,14,9,26),(38,13,4,27),(42,10,3,25),(45,6,2,26)]:
        cell(-r,-r+4,z,2*r,2*r-8,h,c)
        for s in (-1,1):
            y=r-4 if s>0 else -r
            if r>6:
                cell(4-r,y,z,r-6,4,h,c+1)
                cell(2,y,z,r-6,4,h,c+1)
            cell(-2,y,z,4,4,h,21)
    cell(-3,-3,47,6,6,1,23)


def vane():
    cell(-4,-4,0,8,8,2,17)
    cell(-2,-2,2,4,4,2,18)
    cell(-1,-1,4,2,2,20,20)
    cell(-2,-2,23,4,4,2,16)
    for i in range(5):
        d=6-2*(i//2)
        cell(2+i*3,-d//2,24-i,3,d,d,27 if i%2==0 else 21)
    cell(0,-1,22,3,2,2,25)


def cleat():
    cell(-6,-4,0,12,8,2,18)
    for x in (-4,2):
        cell(x,-2,2,2,4,6,22)
        cell(x-1,-3,7,4,6,2,24)
    cell(-7,-1,5,14,2,2,17)
    for i in range(3):
        cell(-5,-3,2+i,10,6,1,24+i%2)


def pad():
    cell(-12,-12,0,24,24,1,29)
    for x in (-10,8):
        cell(x,-10,1,2,20,1,21)
        cell(-8,x,1,16,2,1,21)
    for i in range(6):
        cell(i-3,i-3,1,1,1,1,25)
        cell(i-3,2-i,1,1,1,1,25)


def signal():
    cell(-4,-4,0,8,8,3,18)
    for i in range(4):
        cell(-2,-2,3+i*3,4,4,3,21 if i%2 else 27)
    cell(-4,-4,15,8,8,2,16)
    cell(-3,-3,17,6,6,5,25)
    cell(-2,-2,22,4,4,2,21)


def steps():
    for i in range(4):
        cell(-6,-8+4*i,0,12,4,2+i*2,23+i%2)
    for x in (-6,5):
        for j in range(4):
            cell(x,-7+j*4,2+j*2,1,1,7,17)
            cell(x,-8+j*4,8+j*2,1,4,3,25)


items={
    balloon:("Sunrise balloon","striped envelope",(1.38,2,1.25),(-4,3.125,0,0)),
    vane:("Wind sock","striped cone",(.875,3,.875),(-4,-2.625,0,0)),
    cleat:("Mooring cleat","cable wraps",(1.5,1,1),(0,2,0,0)),
    pad:("Landing target","touchdown cross",None,(4,3,0,0)),
    signal:("Field beacon","amber lamp",(1,3,1),(0,-2,0,0)),
    steps:("Boarding steps","twin rails",(1.5,1,2),(4,-2.625,0,0)),
}
route=[(-6.75,0),(6.875,0)]
