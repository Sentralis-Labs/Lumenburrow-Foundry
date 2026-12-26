from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","clockwork","belfry"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Clock Tower Modules"
category="structure"


def frame(posts=True):
    if posts:
        for x in (-11,8):
            for y in (-11,8):
                cell(x,y,4,3,3,15,17)
                for j in (2,19):cell(x-1,y-1,j,5,5,2,18)
    cell(-12,-12,22,24,24,2,27)
    cell(-11,-11,21,22,22,1,26)


def arch():
    frame(False)
    for x in (-12,8):
        cell(x,-10,2,4,20,19,18)
        for i in range(5):
            cell(x,-11,4*i+2,4,1,3,19)
        cell(x,-12,0,4,24,2,17)
    cell(-8,-10,18,16,20,4,19)
    cell(-2,-11,18,4,2,3,26)


def closed():
    frame()
    cell(-12,-12,0,24,24,2,27)
    cell(-8,-9,2,16,18,19,17)


def dial():
    closed()
    cell(-8,-10,4,16,2,16,26)
    cell(-7,-11,5,14,1,14,21)
    for a in (-6,5):
        cell(a,-12,11,1,1,2,17)
        cell(-1,-12,12+a,2,1,1,17)
    cell(0,-12,11,1,1,5,16)
    cell(-4,-12,11,4,1,1,16)
    cell(-1,-12,10,2,1,1,23)


def bell():
    frame()
    cell(-12,-12,0,24,24,2,27)
    cell(-1,-1,6,2,2,2,16)
    for i in range(4):
        r=7-i
        cell(-r,-r,7+i*3,2*r,2*r,3,25 if i==0 else 26)
    cell(-2,-2,4,4,4,3,25)
    cell(-3,-3,19,6,6,2,25)


def weights():
    closed()
    for i,x in enumerate((-6,-1,4)):
        cell(x,-10,4+i*3,2,1,17-i*3,26)
        cell(x-1,-12,3+i*3,4,3,5,25)
        cell(x,-12,8+i*3,2,2,1,24)


def gallery():
    frame()
    cell(-12,-12,0,24,24,2,27)
    for x in (-11,9):
        cell(x,-9,2,2,18,6,28)
    for y in (-11,9):
        cell(-10,y,7,20,2,1,26)
        for x in range(-7,8,2):cell(x,y,2,1,1,5,28)
    cell(-2,-2,2,4,4,19,17)


def spire():
    cell(-12,-12,0,24,24,2,26)
    for i in range(5):
        r=11-i*2
        cell(-r,-r,2+i*3,2*r,2*r,3,27+i%3)
    cell(-1,-1,17,2,2,7,25)
    cell(-2,-2,19,4,4,3,26)


items={
    arch:("Tower arch","stone entry",None,(-3,2.724,0,0)),
    dial:("Clock dial","hands",(3,3,3),(0,2.724,0,0)),
    bell:("Great bell","belfry",(2.983,3,2.983),(3,2.724,0,0)),
    weights:("Counterweights","chains",(3,3,2.983),(-3,-2.724,0,0)),
    gallery:("Watch gallery","balustrade",(2.971,3,2.971),(0,-2.724,0,0)),
    spire:("Copper spire","finial",None,(3,-2.724,0,0)),
}
proxies={
    "arch":[proxy(s*1.25,1.125,0,.5,2.25,3) for s in (-1,1)]+[proxy(0,2.625,0,3,.75,3)],
    "spire":[proxy(0,.625,0,2.753,1.25,2.753),proxy(0,1.875,0,1,1.25,1)],
}
route=[(-5.996,0),(5.982,0)]
