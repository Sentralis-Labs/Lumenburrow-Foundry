"""Voxel Treetop Fortress. A deck spans 24 cells, the trunk is 32 high."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","owl","fortress"]
palette.extend("271e32 493036 744237 9f5f39 bd8041 e4ac59 f5d399 fff4d2 193c41 286250 52924d 9bcc53 a92b44 ef5940 ffb630 8694a0".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Treetop Fortress"
category="structure"


def deck():
    for y in (-9,6):
        cell(-12,y,0,24,3,2,17)
    for j in range(8):
        cell(-12+3*j,-12,2,3,24,1,19+j%2)


def landing():
    deck()
    for x in (-12,9):
        for y in (-12,9):
            cell(x,y,3,3,3,5,18)
            cell(x,y,8,3,3,1,21)
            cell(x+1,y+1,9,1,1,2,17)


def gate():
    deck()
    for x in (-12,8):
        for z,h in ((3,2),(7,10),(19,2)):
            cell(x,-2,z,4,4,h,18)
        for z in (5,17):
            cell(x,-3,z,4,6,2,21)
        cell(x+1,-3,9,2,1,6,28)
    cell(-12,-3,21,24,6,3,17)
    cell(-12,-4,24,24,8,2,24)
    cell(-10,-3,26,20,6,2,25)
    cell(-7,-2,28,14,4,2,26)
    cell(-3,-5,22,6,2,4,28)
    for x in (-2,1):
        cell(x,-6,24,1,1,1,30)
    cell(-1,-6,22,2,1,1,21)


def parapet():
    deck()
    cell(-12,9,3,24,3,7,18)
    for i in range(6):
        x=-12+4*i
        cell(x,8,3,3,1,7,19+i%2)
        cell(x,9,10,3,3,3,18)
        cell(x,8,13,3,4,1,21)
    cell(-12,7,8,24,1,1,17)


def crossing():
    deck()
    for y in (-12,10):
        for x in (-12,-1,10):
            cell(x,y,3,2,2,9,18)
            cell(x,y,12,2,2,1,22)
        for z in (6,10):
            for x in (-10,1):
                cell(x,y,z,9,1,1,21)
        for x in (-8,-4,3,7):
            cell(x,y,7,1,1,3,17)


def signal():
    deck()
    cell(7,7,3,5,5,5,17)
    for z,h in ((8,2),(11,13),(25,4)):
        cell(8,8,z,3,3,h,18)
    for z in (10,24):
        cell(7,7,z,5,5,1,21)
    cell(-6,9,26,14,1,1,17)
    cell(-5,9,16,10,1,10,28)
    cell(-4,9,15,8,1,1,29)
    cell(-3,9,14,6,1,1,28)
    cell(-2,8,19,4,1,4,30)
    cell(-1,7,20,2,1,2,17)
    for x in (-4,2):
        cell(x,8,21,2,1,3,22)


def trunk():
    cell(-5,-5,0,10,10,30,18)
    for x in (-7,5):
        for y in (-4,1):
            cell(x,y,0,2,3,29 if y<0 else 24,19)
    for y in (-7,5):
        for x in (-4,1):
            cell(x,y,0,3,2,26 if x<0 else 30,17)
    for s in (-1,1):
        for j in range(4):
            a=4+j*2
            x=a-2 if s==1 else -a-2
            cell(x,-2,17+3*j,4,4,4,18)
        cell(5 if s==1 else -12,-6,23,7,5,3,25)
        cell(6 if s==1 else -11,-7,26,5,6,2,26)
    cell(-12,-4,30,24,8,2,17)
    for x in (-4,2):
        cell(x,-9,30,2,5,2,18)
        cell(x,4,30,2,5,2,18)


items={
    gate:("Owl crest gate","entrance arch",None,(-3,2.511,0,0)),
    landing:("Perch landing","corner post",None,(0,2.511,0,0)),
    parapet:("Timber battlements","guard wall",None,(3,2.511,0,0)),
    signal:("Sun pennant","banner pole",None,(-3,-2.511,0,0)),
    crossing:("Rope span","bridge rails",None,(0,-2.511,0,0)),
    trunk:("Canopy column","foliage trunk",None,(3,-2.511,0,0)),
}
floor=proxy(0,.1875,0,3,.375,3)
proxies={
    "gate":[floor,proxy(0,3.1875,0,3,1.125,1)]+[proxy(s*1.25,1.5,0,.5,2.25,.75) for s in (-1,1)],
    "landing":[floor]+[proxy(x,.875,y,.375,1,.375) for x in (-1.3125,1.3125) for y in (-1.3125,1.3125)],
    "parapet":[floor,proxy(0,1.0625,-1.25,3,1.375,.5)],
    "signal":[floor,proxy(1.1875,1.999,-1.1875,.625,3.248,.625),proxy(.125,2.5625,-1.125,1.75,1.625,.375)],
    "crossing":[floor]+[proxy(0,1,s*1.375,3,1.25,.25) for s in (-1,1)],
    "trunk":[proxy(0,1.4375,0,1.75,2.875,1.75),proxy(0,3.4375,0,3,1.125,1.75)],
}
route=[(-5.23,0),(5.26,0)]
