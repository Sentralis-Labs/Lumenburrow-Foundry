"""Voxel Portable Shelter Equipment. Original Foundry scenery."""
from source.mesh import box, palette

category = "structure"
theme = ["voxel","expedition","survey"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("1b2432 454541 815838 996c49 dcb872 e6e9d0 183e36 357458 f5bd3c 5c6571 adb4af f67226".split())
sides = (-1,1)


def block(x,y,z,w,d,h,c):
    box((x+w/2)/8,(y+d/2)/8,(z+h/2)/8,w/8,d/8,h/8,c)

title = "Voxel Portable Shelter Equipment"

def bundle():
    block(-5,-2,0,10,4,4,S)
    block(-5,-1,4,10,2,1,F)
    for x in (-4,3):
        block(x,-3,1,1,6,3,D)
        block(x,-3,4,1,6,2,I)
        block(x,-4,2,1,1,1,C)
    block(-3,0,5,6,1,1,H)
    block(-2,0,6,4,1,1,T)


def quiver():
    block(-3,-2,0,6,4,6,F)
    block(-3,-3,6,6,6,2,S)
    block(-2,-3,3,4,1,2,C)
    for x in range(5):
        h=6+x%3
        block(x-2,0,8,1,1,h,I if x%2 else B)
        block(x-2,0,8+h,1,1,1,C)
    block(-4,0,1,1,1,5,H)


def pegs():
    block(-5,-2,0,10,4,4,T)
    block(-5,-3,1,10,1,2,H)
    for i in range(5):
        x=i*2-5
        block(x,0,4,1,1,4+i%2,I)
        block(x,0,8+i%2,2,1,1,C)
        block(x,-3,3,1,1,1,S)


def cord():
    block(-5,-3,0,10,6,1,D)
    for x in (-4,3):
        block(x,-1,1,1,2,4,I)
    block(-5,-1,5,2,2,1,B)
    block(3,-1,5,2,2,1,B)
    for i in (-3,2):
        block(i,-3,3,1,6,5,F)
        block(i,-2,2,1,4,1,F)
        block(i,-2,8,1,4,1,F)
    for i in range(-2,2):
        block(i,-2,4,1,4,3,C if i%2 else G)
    block(5,-1,5,1,1,3,D)
    block(5,-1,8,3,1,1,H)


def roll():
    block(-6,-2,0,12,4,6,F)
    for y in (-3,2):
        block(-6,y,1,12,1,4,S)
    for x in (-7,6):
        block(x,-2,1,1,4,4,W)
        block(x+(-1 if x<0 else 1),-1,2,1,2,2,T)
    for x in (-4,3):
        block(x,-4,1,1,8,6,D)
        block(x,-5,2,1,1,2,C)


def bivouac():
    block(-8,-5,0,16,10,1,D)
    for x in (-7,6):
        block(x,-4,1,1,8,2,I)
    block(-7,-4,3,14,8,2,C)
    for i in range(4):
        for s in sides:
            block(-6,(-4+i) if s<0 else 3-i,5+i,12,1,2,S if i%2 else F)
    block(-6,-1,10,12,2,1,G)
    block(-4,-2,5,2,4,1,W)


def screen():
    for i in range(5):
        x,y=i*3-7,abs(i-2)
        block(x,y-2,0,3,4,1,I)
        block(x,y-1,1,3,2,9,S if i%2 else F)
        block(x,y-1,10,3,2,1,C)
        block(x+1,y-2,3,1,1,4,H)


def shade():
    for s in sides:
        x=6*s
        block(x-1,-3,0,2,6,1,I)
        block(x,0,1,1,1,9,H)
    block(-7,0,10,15,1,2,S)
    for i in range(4):
        for s in sides:
            block(-7,(1+i) if s>0 else -1-i,10-i,15,1,2,F if i%2 else S)
    block(-7,0,12,15,1,1,C)
    block(-5,-2,0,10,4,2,T)


items = {
    bundle: ("Packed rain fly","cloth",(1.25,.75,.625),(-4.5,1.967,0,0)),
    quiver: ("Shelter pole quiver","canvas",(.75,1.75,.625),(-1.5,1.967,0,0)),
    pegs: ("Shelter peg pouch","stakes",(1,1,.5),(1.5,1.967,0,0)),
    cord: ("Guy line reel","rope",(1.125,.875,.625),(4.5,1.967,0,0)),
    roll: ("Insulated bedding roll","sleep",(1.625,.75,.75),(-4.5,-1.967,0,0)),
    bivouac: ("Raised bivouac","tent",(1.875,1.125,1.125),(-1.5,-1.967,0,0)),
    screen: ("Accordion wind screen","wind",(1.75,1.375,.625),(1.5,-1.967,0,0)),
    shade: ("Foldout supply shade","fly",(1.75,1.25,.875),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
