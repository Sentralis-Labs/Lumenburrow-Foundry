"""Voxel Dinosaurs. Six prehistoric silhouettes on a 125 mm grid."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","cycad","dinosaur"]
palette.extend("1c2533 51352c 82503b b47245 d9a054 f4ce75 ffe9b2 fff9e6 1f4640 267463 61a94d adce50 994038 e8653d 39759a 65c4be".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Dinosaurs"
category="animal"


def legs(w,d,h,c):
    for x in (-w,w-3):
        for y in (-d,d-3):
            cell(x,y,0,3,3,h,c)
            cell(x,y-1,0,3,1,1,22)


def eyes(w,y,z):
    for x in (-w-1,w):
        cell(x,y,z,1,1,1,16)
        cell(x,y+1,z,1,1,1,21)


def horn():
    legs(5,6,5,18)
    cell(-5,-6,5,10,12,6,19)
    cell(-6,-8,6,12,2,9,28)
    cell(-4,-13,5,8,5,6,20)
    eyes(4,-11,9)
    for x in (-3,2):
        cell(x,-16,10,1,4,1,23)
        cell(x,-14,11,1,4,1,22)
    cell(-1,-15,6,2,2,3,22)
    for x in (-5,-1,3): cell(x,-8,15,2,2,1,21)
    cell(-2,6,6,4,6,3,19)
    cell(-1,12,6,2,4,2,20)


def rex():
    for x in (-4,1):
        cell(x,-3,0,3,6,2,24)
        cell(x,0,2,3,4,7,25)
        cell(x,-4,0,3,1,1,22)
    cell(-4,-5,9,8,10,7,25)
    cell(-3,-8,12,6,3,6,26)
    cell(-4,-15,18,8,10,5,25)
    cell(-3,-14,15,6,6,2,26)
    for x in (-3,2):
        for y in (-15,-13,-11): cell(x,y,17,1,1,1,22)
    eyes(4,-10,21)
    for x in (-3,2): cell(x,-16,20,1,1,1,24)
    for x in (-5,4):
        cell(x,-7,11,1,4,2,26)
        cell(x,-8,10,1,1,2,22)
    for i in range(3):
        cell(i-3,5+i*4,10-i,6-2*i,4,5-i,25)


def longneck():
    legs(5,6,8,30)
    cell(-6,-7,8,12,14,7,30)
    cell(-3,-9,12,6,5,8,31)
    cell(-2,-11,20,4,5,8,31)
    cell(-3,-15,28,6,9,4,30)
    eyes(3,-11,30)
    cell(-2,-16,28,4,1,2,31)
    for i in range(4):
        cell(-4+i,7+i*4,10-i,8-i*2,4,4-i//2,30)
    for y in (-4,0,4):
        cell(-4,y,15,8,2,1,31)


def plates():
    legs(4,5,4,24)
    cell(-5,-6,4,10,12,5,25)
    cell(-4,-4,9,8,8,2,26)
    for i,h in enumerate([3,5,7,6,4]):
        y=-5+2*i
        cell(-1,y,9 if i==0 else 11,2,2,h,28+i%2)
    cell(-2,-10,4,4,4,3,25)
    cell(-2,-14,3,4,4,4,26)
    eyes(2,-12,5)
    cell(-1,-15,3,2,1,2,24)
    cell(-2,6,5,4,5,3,25)
    cell(-1,11,6,2,5,2,26)
    for x in (-4,1):
        cell(x,13,7,3,1,1,22)


def club():
    legs(5,5,3,17)
    cell(-6,-6,3,12,12,5,18)
    for i in range(3):
        for j in range(4):
            cell(-6+i*4,-6+j*3,8,4,3,1+i%2,19+(i+j)%2)
    for y in (-5,-1,3):
        for x in (-8,6):
            cell(x,y,6,2,2,1,22)
    cell(-3,-11,3,6,5,4,19)
    eyes(3,-9,5)
    cell(-2,-12,3,4,1,2,17)
    cell(-1,6,4,2,5,2,18)
    cell(-3,11,3,6,4,4,20)


def crest():
    for x in (-3,1):
        cell(x,-1,0,2,5,1,28)
        cell(x,2,1,2,2,5,29)
    cell(-3,-4,6,6,9,5,29)
    cell(-2,-6,9,4,3,5,20)
    cell(-3,-10,14,6,6,4,29)
    eyes(3,-8,16)
    cell(-2,-14,14,4,4,2,17)
    for i in range(4):
        cell(-1,-7+i*2,18+i,2,2,2,21)
    for x in (-4,3): cell(x,-5,4,1,3,4,20)
    for i in range(3):
        cell(-1,5+i*3,7-i,2,3,3,29)


items={
    horn:("Triceratops","crown frill",(1.375,1.375,3.25),(-4,3.25,0,0)),
    rex:("Tyrannosaurus","toothed jaw",(1.125,2.625,3.375),(0,3.25,0,0)),
    longneck:("Brachiosaurus","high browse",(1.5,2,3.75),(4,3.75,0,0)),
    plates:("Stegosaurus","sail plates",(1.25,1.625,3),(-4,-3.25,0,0)),
    club:("Ankylosaurus","tail mace",(1.625,1.125,2.75),(0,-3.25,0,0)),
    crest:("Parasaurolophus","backward crest",(.875,2,2.75),(4,-3.25,0,0)),
}
route=[(-6.115,0),(6.1,0)]
