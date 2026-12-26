"""Voxel Cycad Valley. Prehistoric scenery in eighth metre cells."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","cycad","dinosaur"]
palette.extend("1c2533 51352c 82503b b47245 d9a054 f4ce75 ffe9b2 fff9e6 1f4640 267463 61a94d adce50 994038 e8653d 39759a 65c4be".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Cycad Valley"
category="structure"


def fern():
    cell(-5,-5,0,10,10,2,24)
    for i in range(6):
        cell(-2,-2,2+i*3,4,4,3,17+i%2)
    cell(-3,-3,20,6,6,3,25)
    for s in (-1,1):
        for i in range(4):
            x=3+2*i if s>0 else -5-2*i
            w=[2,3,2,1][i]
            z=[21,22,21,20][i]
            cell(x,-w,z,2,2*w,2,26+i%2)
            cell(-w,x,z,2*w,2,2,25+i%2)
    cell(-1,-1,23,2,2,3,27)


def cycad():
    cell(-4,-4,0,8,8,3,18)
    cell(-3,-3,3,6,6,4,17)
    cell(-2,-2,7,4,4,4,20)
    for i in range(4):
        for s in (-1,1):
            x=3+i*2 if s>0 else -5-i*2
            cell(x,-1,5+i,2,2,2,24+i)
            cell(-1,x,5+i,2,2,2,24+i)
            for t in (-1,1):
                y=i+1 if t>0 else -3-i
                cell(i+1 if s>0 else -3-i,y,7+i*2,2,2,3,26+i%2)


def nest():
    cell(-8,-7,0,16,14,2,18)
    for s in (-1,1):
        cell(-8,5 if s>0 else -7,2,16,2,2,20)
        cell(6 if s>0 else -8,-5,2,2,10,2,19)
    for x,y in [(-3,-2),(3,-2),(0,2)]:
        cell(x-1,y-1,2,2,2,1,22)
        cell(x-2,y-2,3,4,4,4,23)
        cell(x-1,y-1,7,2,2,1,22)
        cell(x,y-3,5,1,1,1,20)


def prints():
    cell(-10,-10,0,20,20,2,19)
    for x,y in [(-5,-8),(4,1)]:
        cell(x-3,y,2,7,3,1,17)
        for i in (-1,0,1):
            cell(x+3*i,y+3,2,1,5-abs(i)*2,1,18)


def log():
    cell(-11,-3,0,22,6,8,17)
    for s in (-1,1):
        cell(-11,3 if s>0 else -4,2,22,1,4,18)
        x=11 if s>0 else -12
        cell(x,-3,1,1,6,6,20)
        cell(x+s,-2,2,1,4,4,19)
        cell(x+s*2,-1,3,1,2,2,21)
    cell(1,-2,8,4,4,3,18)
    cell(1,-2,11,4,4,1,20)
    cell(-8,-2,8,6,3,1,25)


def spring():
    cell(-10,-10,0,20,20,2,16)
    cell(-8,-8,2,16,14,1,30)
    for i,h in enumerate([5,9,12,8,6]):
        cell(i*4-10,6,2,4,4,h+1,24)
        cell(i*4-10,6,3+h,4,4,1,25)
    cell(-2,5,3,4,1,13,31)
    for x,y in [(-3,3),(2,2),(-1,-3)]:
        cell(x,y,3,3,1,1,31)
    for x in (-10,8):
        cell(x,-9,2,2,15,3,24)


items={
    fern:("Tree fern","drooping fronds",(1.18,2.625,1.18),(-4,2.5,0,0)),
    cycad:("Cycad cone","radial crown",(1.25,1.25,1.25),(0,2.5,0,0)),
    nest:("Speckled clutch","three eggs",(2,.75,1.75),(4,2.5,0,0)),
    prints:("Three toe tracks","mud impressions",(2.5,.25,2.5),(-4,-2.5,0,0)),
    log:("Petrified trunk","ringed ends",(3,1,1),(0,-2.5,0,0)),
    spring:("Basalt spring","cascade",(2.5,.375,2.5),(4,-2.5,0,0)),
}
route=[(-6.018,0),(6.115,0)]
