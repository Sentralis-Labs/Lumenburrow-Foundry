"""Voxel Mountain Guardians. Shrine carvings on stepped plinths."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","mountain","monastery"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Mountain Guardians"
category="structure"


def plinth(w,d):
    cell(-w,-d,0,w*2,d*2,2,17)
    cell(1-w,1-d,2,2*w-2,2*d-2,1,25)
    cell(2-w,2-d,3,2*w-4,2*d-4,1,18)


def lion():
    plinth(9,8)
    cell(-4,-3,4,8,8,9,19)
    cell(-6,-5,12,12,9,10,17)
    cell(-4,-6,13,8,2,7,20)
    cell(-3,-8,13,6,2,3,21)
    cell(-1,-9,15,2,1,2,16)
    for x in (-5,2):
        cell(x,-6,4,3,5,3,20)
        cell(x,-4,6,3,4,7,18)
        cell(x,-5,20,3,3,3,25)
        cell(x,-7,17,3,1,1,26)
    for i in range(5):
        cell(-5+2*i,-6,19,2,1,2+i%2,25 if i%2 else 24)
    cell(-1,-7,20,2,1,2,30)


def crane():
    plinth(8,7)
    for x in (-3,1):
        cell(x,-1,4,2,2,9,17)
        cell(x,-4,4,2,4,1,26)
    cell(-4,-3,12,8,9,5,20)
    cell(-2,-4,15,4,4,10,21)
    cell(-2,-6,23,4,5,4,21)
    cell(-2,-5,27,4,3,1,24)
    cell(-1,-10,23,2,4,2,25)
    for s in (-1,1):
        cell(2*s-1,-6,25,2,1,1,16)
        for i in range(4):
            cell((4+i*2)*s-1,0,13+2*i,3,4,6,20 if i<3 else 16)
            cell((4+i*2)*s-1,4,12+2*i,3,3,4,17)


def turtle():
    plinth(9,10)
    for x in (-7,4):
        for y in (-6,3):
            cell(x,y,4,3,4,3,28)
    cell(-6,-5,6,12,12,4,27)
    for i in range(3):
        cell(-7+i*2,-6+i*2,9+i*2,14-4*i,14-4*i,2,28+i)
    cell(-3,-9,7,6,5,4,29)
    for x in (-2,1):
        cell(x,-10,9,1,1,1,26)
    cell(-1,-1,15,2,3,5,17)
    cell(-3,-2,20,6,5,2,25)
    cell(-2,-1,22,4,3,2,26)


def hare():
    plinth(7,7)
    cell(-4,-3,4,8,7,10,19)
    cell(-5,-4,13,10,8,7,21)
    for s in (-1,1):
        cell(3*s-2,-6,4,4,4,2,21)
        cell(3*s-1,-5,14,2,1,3,16)
        cell(3*s-1,-2,20,2,4,9+s,20)
        cell(3*s-1,-3,21,2,1,6+s,24)
        cell(3*s-1,-5,9,2,3,3,21)
    cell(-1,-5,13,2,1,2,24)
    cell(-2,-6,8,4,3,4,25)
    cell(-1,-7,9,2,1,2,26)


def ram():
    plinth(10,7)
    cell(-5,-3,4,10,8,8,18)
    cell(-4,-4,11,8,7,8,20)
    cell(-3,-6,11,6,3,4,17)
    for s in (-1,1):
        x=7*s
        cell(x-4,-3,17,8,4,3,25)
        cell(x+3*s-1,-3,10,2,4,8,26)
        cell(x-3,-3,9,6,4,3,25)
        cell(x-1,-3,11,2,4,3,26)
        cell(s*2-1,-5,15,2,2,2,29)
        cell(s*3-2,-5,4,4,3,3,17)
    cell(-1,-6,5,2,3,5,28)
    cell(-2,-6,9,4,3,2,30)


def serpent():
    plinth(9,9)
    for i in range(3):
        cell(-7+i,-6+i,4+3*i,14-2*i,13-2*i,3,27+i)
        cell(-5+i,-7+i,5+3*i,10-2*i,1,1,26)
    cell(-2,1,13,4,4,9,28)
    cell(-4,-4,20,8,8,5,29)
    cell(-3,-7,19,6,4,3,28)
    for s in (-1,1):
        cell(s*3-1,-5,22,2,1,2,31)
        cell(s*5-2,1,15,4,3,10,27)
        cell(s*5-1,0,17,2,1,6,25)
    cell(-1,-1,25,2,3,3,26)


items={
    lion:("Lion of dawn","sun crest",(1.853,2.681,1.646),(-3.682,2.317,0,0)),
    crane:("Crane of winds","raised wings",(1.265,3.316,1.269),(0,2.317,0,0)),
    turtle:("Turtle of rivers","shell lantern",(1.974,2.357,2.123),(3.682,2.317,0,0)),
    hare:("Hare of dusk","moon disk",(1.384,3.146,1.311),(-3.682,-2.317,0,0)),
    ram:("Ram of stone","curled horns",(2.25,2.31,1.367),(0,-2.317,0,0)),
    serpent:("Serpent of rain","coils hood",(1.868,2.987,1.821),(3.682,-2.317,0,0)),
}
route=[(-5.837,0),(5.948,0)]
