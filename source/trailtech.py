"""Voxel Trail Survey Instruments. Original Foundry scenery."""
from source.mesh import box, palette

category = "structure"
theme = ["voxel","expedition","survey"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("1b2432 454541 815838 996c49 dcb872 e6e9d0 183e36 357458 f5bd3c 5c6571 adb4af f67226".split())
sides = (-1,1)


def block(x,y,z,w,d,h,c):
    box((x+w/2)/8,(y+d/2)/8,(z+h/2)/8,w/8,d/8,h/8,c)

title = "Voxel Trail Survey Instruments"

def sight():
    for s in sides:
        for i in range(4):
            block(-5+i if s<0 else 3-i,-2,i*2,2,3,2,I)
    block(-2,-1,8,4,2,2,C)
    block(-1,-1,10,2,2,2,D)
    block(-3,-1,12,7,2,2,F)
    block(-5,-2,11,2,4,4,S)
    block(4,-2,11,2,4,4,C)
    block(6,-1,12,1,2,2,B)
    block(0,-2,12,2,1,1,W)


def target():
    block(-4,-2,0,8,4,1,I)
    block(-1,-1,1,2,2,7,S)
    block(-4,-1,8,8,2,8,D)
    for x in (-3,0):
        for z in (9,12):
            block(x,-2,z,3,1,3,C if (x<0)==(z<12) else W)
    block(-1,-3,11,2,1,2,S)
    block(-3,0,16,6,1,1,G)


def staff():
    block(-3,-2,0,6,4,1,D)
    for i in range(6):
        block(-1,-1,1+i*3,2,2,3,W if i%2 else C)
        block(-1,-2,2+i*3,1,1,1,D)
    block(-2,-1,19,4,2,1,I)
    block(-2,-2,12,7,4,1,S)
    block(4,-2,13,1,4,2,G)


def terrain():
    for x in (-5,3):
        block(x,-3,0,2,6,5,I)
    block(-6,-4,5,12,8,1,D)
    block(-5,-3,6,10,6,1,S)
    for i,h in enumerate((2,4,3,1,2)):
        block(i*2-5,0,7,2,3,h,F)
        block(i*2-5,0,7+h,2,2,1,W)
    for i in range(4):
        block(i*2-4,-3+i%2,7,2,1,1,C)


def dial():
    block(-3,-3,0,6,6,1,I)
    block(-1,-1,1,2,2,6,F)
    block(-4,-4,7,8,8,1,D)
    block(-3,-3,8,6,6,1,B)
    for i in range(-2,3):
        block(i,i,9,1,1,1,C if i>=0 else W)
    block(0,0,10,1,1,1,D)
    block(-1,3,8,2,1,2,G)


def mast():
    block(-3,-3,0,6,6,1,S)
    block(-1,-1,1,2,2,14,I)
    block(-2,-2,10,4,4,2,D)
    block(-4,-1,15,8,2,1,W)
    for i in range(3):
        block(-7+i,-1,15-i,1,2,2*i+1,C)
    block(4,0,13,2,1,5,F)
    block(6,0,12,2,1,7,F)
    block(-1,-1,16,2,2,2,G)


def slope():
    block(-5,-2,0,10,4,1,I)
    block(-5,0,1,10,1,3,S)
    for i in range(5):
        block(-5+i,0,4,1,1,i+1,F)
        block(i,0,4,1,1,5-i,F)
        block(i,0,9-i,1,1,1,C)
    block(-1,-1,3,2,1,5,W)
    block(-2,-1,2,4,1,1,G)
    block(-1,-2,7,2,1,1,D)


def printer():
    block(-3,-2,0,6,5,6,S)
    block(-4,-3,6,8,6,3,I)
    block(-3,-3,9,6,3,1,D)
    block(-3,0,9,6,3,3,F)
    block(-2,1,12,4,1,3,W)
    block(-2,-5,8,4,2,1,W)
    block(2,-1,10,1,1,1,C)
    block(-3,-4,6,2,1,1,G)


items = {
    sight: ("Stepped survey sight","level",(1,1.625,.375),(-4.5,1.967,0,0)),
    target: ("Range reference panel","target",(.875,1.875,.5),(-1.5,1.967,0,0)),
    staff: ("Sliding survey staff","measure",(.5,2.375,.375),(1.5,1.967,0,0)),
    terrain: ("Terrain relief board","map",(1.375,1.25,.875),(4.5,1.967,0,0)),
    dial: ("Trail bearing dial","compass",(.875,1.125,.875),(-4.5,-1.967,0,0)),
    mast: ("Ridge wind vane","wind",(.5,2,.5),(-1.5,-1.967,0,0)),
    slope: ("Slope pointer","grade",(1.125,.875,.375),(1.5,-1.967,0,0)),
    printer: ("Field map plotter","print",(.875,1.375,.625),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
