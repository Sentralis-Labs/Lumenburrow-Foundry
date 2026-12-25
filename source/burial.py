"""Voxel Crypt Reliquary. Jade lights, ochre stone and basalt inscriptions."""
from source.collision import box as proxy
from source.mesh import box, palette

theme=["voxel","crypt","fantasy"]
category="structure"
palette.extend("191d31 2b2d45 484564 746381 806051 ae7956 d4a868 f3d898 125457 208682 55c9ad a2ffe2 8b3742 d05648 813f54 ea9e56".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/32,(2*y+d)/32,(2*z+h)/32,w/16,d/16,h/16,c)


def seal(x,y,z):
    for j,w in enumerate([1,2,3,2,1]):
        cell(x-w,y,z+j,2*w,1,1,27 if j==2 else 26)


title="Voxel Crypt Reliquary"


def niche():
    cell(-24,5,0,48,3,52,16)
    for x in (-24,-9,6,21):
        cell(x,-7,0,3,12,48,20)
        for j in range(4):
            cell(x,-8,j*13+4,3,1,5,21)
    for z in (0,16,32,48):
        cell(-24,-8,z,48,13,4,18)
        cell(-24,-9,z+1,48,1,2,22)
    for x in (-15,0,15):
        for z in (4,20,36):
            cell(x-4,3,z+2,8,2,8,24)
            seal(x,2,z+3)


def casket():
    cell(-5,-4,0,10,8,2,21)
    cell(-4,-3,2,8,6,5,24)
    cell(-5,-4,7,10,8,1,22)
    for i in range(2):
        cell(-4+i,-3+i,8+i,8-i*2,6-i*2,1,25+i)
    for x in (-4,3):
        cell(x,-4,2,1,8,5,23)
    seal(0,-4,2)


def altar():
    cell(-15,-8,0,30,16,3,17)
    for s in (-1,1):
        x=s*10
        cell(x-3,-6,3,6,12,9,21)
        cell(x-4,-7,11,8,14,2,22)
        seal(x,-7,5)
    cell(-16,-9,13,32,18,3,18)
    cell(-6,-9,16,12,18,1,28)
    cell(-6,-10,8,12,1,9,28)
    for x in (-5,4):
        cell(x,-11,8,1,1,9,23)
    seal(0,-11,10)
    for w in range(3):
        cell(-3-w,-3-w,17+w,6+w*2,6+w*2,1,21+w)


def guardian():
    cell(-9,-7,0,18,14,4,17)
    for s in (-1,1):
        x=s*4
        cell(x-3,-5,4,6,10,11,20)
        cell(x-3,-6,4,6,12,3,22)
        cell(s*9-2,-4,16,4,8,13,21)
        cell(s*9-3,-5,26,6,10,4,22)
        cell(s*9-2,-8,16,4,5,4,20)
    cell(-7,-5,15,14,10,12,18)
    cell(-8,-6,13,16,12,4,22)
    cell(-4,-6,19,8,1,7,24)
    seal(0,-7,20)
    cell(-5,-4,27,10,8,10,21)
    cell(-6,-5,34,12,10,4,22)
    cell(-3,-4,38,6,8,3,25)
    for x in (-4,1):
        cell(x,-5,31,3,1,2,27)
    cell(-1,-6,29,2,2,6,23)
    cell(8,-9,5,2,2,28,22)
    cell(7,-10,33,4,4,5,26)
    cell(8,-9,38,2,2,3,27)


def tomb():
    cell(-20,-10,0,40,20,4,17)
    for s in (-1,1):
        x=-20 if s<0 else 17
        y=-10 if s<0 else 7
        cell(x,-10,4,3,20,11,20)
        cell(-17,y,4,34,3,11,21)
        cell(-21,y-1,15,42,5,2,22)
        cell(x-1,-7,15,5,14,2,22)
        for j in range(5):
            seal(j*7-14,-11 if s<0 else 10,7)
    cell(-17,-7,4,34,14,1,28)
    cell(-16,-5,5,7,10,3,29)


def flame():
    cell(-6,-6,0,12,12,2,20)
    for i,w in enumerate([5,4,3,4,5]):
        cell(-w,-w,2+i*2,2*w,2*w,2,21+i%2)
    cell(-6,-6,12,12,12,3,17)
    cell(-4,-4,15,8,8,4,24)
    cell(-3,-3,19,6,6,4,25)
    cell(-2,-2,23,4,4,4,26)
    cell(0,-1,27,2,2,3,27)
    for x in (-5,3):
        cell(x,-1,15,2,3,6,26)


items={
    niche:("Nine recess wall","burial niches",None,[(x,2,0,0) for x in (-3,0,3)]),
    casket:("Jade reliquary","votive chest",None,[(x,1.84,z,0) for x,z in [(-3,.25),(0,1.25),(3,2.25)]]),
    altar:("Offering altar","votive table",(2,1,1.125),(0,.4,0,0)),
    guardian:("Staff sentinel","gate statue",(1.33,2.54,.957),[(x,.4,0,0) for x in (-3.5,3.5)]),
    tomb:("Open sarcophagus","lined coffin",None,(0,-2.5,0,0)),
    flame:("Funeral beacon","jade fire",(.71,1.35,.71),[(x,-2.5,0,0) for x in (-1.95,1.95)]),
}
proxies={"niche":[proxy(0,1.625,0,3,3.25,1)],
         "tomb":[proxy(0,.15625,0,2.5,.3125,1.25)]+
                [proxy(0,.6875,.532*s,2.5,.75,.1875) for s in (-1,1)]+
                [proxy(1.15625*s,.6875,0,.1875,.75,.875) for s in (-1,1)]}
route=[(-4.5,1.19),(4.5,1.19)]
