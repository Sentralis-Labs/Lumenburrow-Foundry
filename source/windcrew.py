"""Balloon festival. Field and flight equipment on a 125 mm grid."""
from source.collision import box as proxy
from source.mesh import box, palette
theme=["voxel","flight","balloon"]
category="furniture"
palette.extend("252043 3a3754 595079 9988a0 d4d0c8 fff5cb 692c32 9e4541 d47a43 f8b642 982542 e04543 ff8047 185774 258fa0 73d6bf".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)




title="Voxel Flight Preparation Equipment"


def cart():
    cell(-8,-4,3,16,8,2,23)
    for x in (-6,4):
        cell(x,-6,2,2,12,2,16)
        for y in (-6,4):
            cell(x-1,y,0,4,2,6,17)
            cell(x-2,y,1,6,2,4,17)
            cell(x,y-1,2,2,4,2,25)
    for i in range(3):
        cell(i*5-7,-3,5,4,6,4,24+i)
        cell(i*5-6,-3,9,2,6,1,21)
    cell(7,-1,4,8,2,1,18)
    cell(14,-3,4,1,6,1,24)


def tank():
    cell(-6,-3,0,12,6,2,16)
    for x in (-5,1):
        cell(x,-2,2,4,4,10,29)
        cell(x-1,-3,3,6,6,2,30)
        cell(x-1,-3,9,6,6,2,30)
        cell(x+1,-1,12,2,2,2,25)
    cell(-4,0,14,8,1,1,17)
    cell(-1,0,15,2,1,2,18)
    cell(-2,-1,17,4,3,1,27)


def chart():
    for x in (-7,5):
        cell(x,-4,0,2,8,1,23)
        cell(x,-1,1,2,2,15,24)
    cell(-8,-3,6,16,2,11,22)
    cell(-7,-4,7,14,1,9,21)
    for j in range(6):
        cell(-6+2*j,-5,8+j,2,1,1,27)
    for x,z in [(-6,12),(1,7),(4,8)]:
        cell(x,-5,z,2,1,2,30)
    cell(-8,-6,5,16,5,1,24)


def cups():
    cell(-4,-4,0,8,8,1,18)
    cell(-2,-2,1,4,4,3,17)
    cell(-1,-1,4,2,2,14,20)
    cell(-2,-2,18,4,4,2,25)
    for s in (-1,1):
        cell(-8 if s<0 else 2,-1,18,6,2,1,16)
        cell(-1,-8 if s<0 else 2,18,2,6,1,16)
        cell(7*s-2,0 if s>0 else -3,17,4,3,4,28)
        cell(-3 if s>0 else 0,7*s-2,17,3,4,4,27)


def burner():
    cell(-5,-4,0,10,8,1,16)
    for x in (-5,4):
        cell(x,-3,1,1,6,8,18)
    cell(-5,-1,7,10,2,2,17)
    for z,w in [(5,2),(7,3),(9,4),(11,3)]:
        cell(-w,-w,z,2*w,2*w,2,22+z%3)
    cell(-2,-2,13,4,4,1,16)
    cell(-1,-1,14,2,2,1,25)


def reel():
    cell(-6,-4,0,12,8,1,17)
    for x in (-5,4):
        cell(x,-2,1,1,4,7,29)
        cell(x,-4,4,1,8,4,30)
        cell(x,-2,8,1,4,2,29)
    for i in range(8):
        cell(i-4,-3,3,1,6,6,24+i%2)
    cell(5,-1,5,2,2,2,16)
    cell(7,-1,5,1,2,5,17)
    cell(8,-1,8,3,2,2,27)


items={
    cart:("Ballast trolley","sand bags",(2,.91,1.63),(-4,2.125,0,0)),
    tank:("Twin gas bottles","valve rail",(1.5,1.52,.75),(-4,-2.375,0,0)),
    chart:("Flight chart","route line",(1.875,2.063,.96),(0,2.125,0,0)),
    cups:("Cup anemometer","wind arms",(.865,2.375,.865),(0,-2.5,0,0)),
    burner:("Burner test rig","heat coils",(1.25,1.73,.98),(4,2.25,0,0)),
    reel:("Tether winch","hand crank",(1.5,1.23,.98),(4,-2.25,0,0)),
}
route=[(-6,0),(6,0)]
