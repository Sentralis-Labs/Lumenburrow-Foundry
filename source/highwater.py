"""Voxel Sandstone Aqueduct. Three metre bays on a 125 mm grid."""
from source.collision import box as proxy
from source.mesh import box, palette
theme=["voxel","desert","water"]
category="structure"
palette.extend("393137 64423a 955236 b96f41 db9249 edb666 ffe0a0 905039 123d4d 16637b 258fa1 73d7cc 57755a 88a04f b23e36 df5833".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)



title="Voxel Sandstone Aqueduct"


def channel(arms):
    cell(-6,-6,0,12,12,2,19)
    cell(-4,-4,2,8,8,2,26)
    for k in range(4):
        def block(x,y,z,w,d,h,c):
            for _ in range(k):
                x,y,w,d=-y-d,x,d,w
            cell(x,y,z,w,d,h,c)
        if k in arms:
            block(6,-6,0,6,12,2,19)
            block(4,-4,2,8,8,2,26)
            for y in (-6,4):
                block(6,y,2,6,2,3,20)
                block(6,y,5,6,2,1,22)
            block(8,-2,4,2,1,1,27)
        else:
            block(4,-4,2,2,8,3,20)
            block(4,-4,5,2,8,1,22)
        block(4,4,2,2,2,3,18)
        block(4,4,5,2,2,1,21)


def trough():
    channel({0,2})
    for y in (-7,6):
        cell(-3,y,1,6,1,2,18)


def elbow():
    channel({2,3})


def fork():
    channel({0,2,3})


def pier():
    cell(-5,-5,0,10,10,3,18)
    cell(-4,-4,5,8,8,12,20)
    for x in (-5,4):
        for y in (-4,3):
            cell(x,y,5,1,1,12,19)
    for z,w,c in ((3,5,21),(17,5,18),(19,5,21),(21,6,22)):
        cell(-w,-w,z,w*2,w*2,2 if z!=21 else 3,c)
    for y in (-5,4):
        cell(-2,y,8,4,1,6,19)
        for j,w in enumerate((1,2,1)):
            cell(-w,y-1 if y<0 else y+1,9+j,2*w,1,1,25)


def arcade():
    for x in (-12,8):
        for z,h in ((2,3),(7,4),(13,4)):
            cell(x,-5,z,4,10,h,20)
        for z in (0,5,11,17):
            cell(x,-6,z,4,12,2,18 if z==0 else 19)
    for j in range(3):
        w=5+j
        for x in (-12,12-w):
            cell(x,-5,19+j,w,10,1,21)
    cell(-12,-6,22,24,12,2,22)
    for y in (-7,6):
        cell(-2,y,21,4,1,3,18)


def stair():
    for i in range(12):
        y=10-i*2
        cell(-5,y,0,10,2,i*2+1,18+i%2)
        cell(-5,y,i*2+1,10,2,1,21)
        for x in (-6,5):
            cell(x,y,0,1,2,i*2+3,19)
    for y in (-11,-3,5):
        for x in (-6,5):
            cell(x,y,14-y,1,1,3,17)


items={
    trough:("Straight channel","open trough",None,[(-3,0,3,0),(0,-3,3,90),(3,-3,3,90)]),
    elbow:("Corner channel","quarter bend",None,(3,0,3,0)),
    fork:("Branch channel","tee junction",None,(0,0,3,0)),
    pier:("Tile pier","blue inset",(1,3,1),[(0,0,0,0),(3,0,0,0)]),
    arcade:("Stepped arcade","stone span",None,[(-3,0,0,0),(0,-3,0,90),(3,-3,0,90)]),
    stair:("Service stairs","twelve rises",None,(-3,2.25,0,0)),
}
proxies={"trough":[proxy(0,.375,0,3,.75,1.5)],
         "elbow":[proxy(-.375,.375,0,2.25,.75,1.5),proxy(0,.375,1.125,1.5,.75,.75)],
         "fork":[proxy(0,.375,0,3,.75,1.5),proxy(0,.375,1.125,1.5,.75,.75)],
         "arcade":[proxy(x,1.25,0,.5,2.5,1.5) for x in (-1.25,1.25)]+[proxy(0,2.6875,0,3,.625,1.5)],
         "stair":[proxy(0,(i+1)/8,(2*i-11)/8,1.5,(i+1)/4,.25) for i in range(12)]}
route=[(-3,1.433),(-3,-.392)]
