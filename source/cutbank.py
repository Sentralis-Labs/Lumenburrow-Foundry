"""Voxel Quarry Terraces. Integer cell extents on a sixteenth-meter forge grid."""
from source.collision import box as proxy
from source.mesh import box, palette

title = "Voxel Quarry Terraces"
theme = ["voxel","quarry","terrain"]
category = "structure"
palette.extend("292338 48394e 72556a 957387 354c63 5690a0 94d5cf bd4830 ff8126 ffe06a 733c36 a86040 e49650".split())


def block(x,y,z,w,d,h,c):
    box((2*x+w)/32,(2*y+d)/32,(2*z+h)/32,w/16,d/16,h/16,c)


def terrace():
    block(-16,-15,0,32,31,12,17)
    for j in range(4):
        for i in range(4):
            block(-16+i*8,-16+j*8,12,8,8,4,18+((i*5+j*3)%7==0))
    for i in range(8):
        z=3+i%3
        block(-16+i*4,-16,0,4,1,z,17)
        block(-16+i*4,-16,z,4,1,4,20+i%2)
        block(-16+i*4,-16,z+4,4,1,8-z,17)


def incline():
    for i in range(16):
        x=-32+i*4
        block(x,-16,0,4,32,i+1,18 if i%2 else 17)
        for y in (-16,14):
            block(x,y,i+1,4,2,2,26 if i%4 else 28)


def dock():
    block(-16,-9,0,32,25,13,17)
    for x in (-16,11):
        block(x,-16,0,5,7,11,20)
    for x in range(-16,16,4):
        block(x,-16,13,4,32,3,26 if x%8 else 27)
        block(x,-16,11,4,2,2,25 if x%8 else 16)


def face():
    block(-16,-5,0,32,12,52,16)
    for j in range(6):
        cuts=(-16,-5,6,16) if j%2 else (-16,-11,1,11,16)
        for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
            d=1+((j*3+i*7)%3)
            block(a,-5-d,8*j,b-a,d,8,17+(i+j)%2)
            if (i+2*j)%5==0:
                block(a+1,-6-d,8*j+3,b-a-2,1,2,21)
                block(a+1,-6-d,8*j+5,2,1,1,22)
    for i,h in enumerate([5,9,7,11]):
        block(-16+i*8,-5,52,8,12,h,17+i%2)


def buttress():
    block(-6,-16,0,12,32,4,16)
    for j in range(6):
        block(-6+j,-16,4+j*4,12-j,32,4,17+j%2)
    for y in (-14,10):
        block(3,y,4,4,4,28,26)
        block(2,y,19,6,4,3,21)
    block(0,-16,28,6,32,3,20)


def portal():
    for y in (-32,20):
        block(-6,y,0,12,12,48,17)
        for j in range(6):
            block(6,y,j*8,2,12,8,18+j%2)
        block(-8,y,0,16,12,5,20)
        block(-8,y,42,16,12,6,20)
        block(8,y+3,35,3,6,6,26)
        block(11,y+4,36,1,4,4,25)
    block(-7,-32,48,14,64,8,26)
    for j in range(16):
        block(7,-32+j*4,49,1,4,4,16 if j%2 else 25)
    for y in (-30,-10,10):
        block(-6,y,56,12,20,4,20)


items={
    incline: ("Haul incline","stepped ramp",None,(-2,3,0,0)),
    terrace: ("Cut terrace","quarry platform",(2,1,2),(1,3,0,0)),
    dock: ("Loading ledge","recessed dock",None,(3,3,0,0)),
    face: ("Ore seam face","exposed strata",(2,3.25,.875),[(x,4.5625,0,0) for x in (-3,-1,1,3)]),
    buttress: ("Retaining end","tiered revetment",(.75,1.75,2),(4.375,3,0,0)),
    portal: ("Tram portal","tunnel opening",None,(-5,0,0,0)),
}
proxies={
    "incline":[proxy(-1.875+i*.25,(i+1)/32,0,.25,(i+1)/16,2) for i in range(16)],
    "portal":[proxy(0,1.5,s*1.625,1,3,.75) for s in (-1,1)]+[proxy(0,3.375,0,.875,.75,4)],
    "dock":[proxy(0,.90625,0,2,.1875,2),proxy(0,.40625,-.21875,2,.8125,1.5625)]+
           [proxy(s*.84375,.40625,.78125,.3125,.8125,.4375) for s in (-1,1)],
}
route=[(-6.5,0),(5,0)]
