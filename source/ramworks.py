from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","reclamation","industrial"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)



title="Voxel Reclamation Machinery"
category="structure"


def frame():
    cell(-13,-8,0,26,16,2,17)
    cell(-10,-7,2,20,14,1,19)
    for x in (-13,9):
        cell(x,-5,2,4,10,20,28)
        cell(x+1,-6,2,2,1,20,20)
        for j in range(4):
            cell(x,-7,3+5*j,4,2,2,27)
            cell(x+1,-8,3+5*j,2,1,1,26)
    cell(-13,-7,22,26,14,4,28)
    cell(-13,-8,22,26,1,1,16)
    for x in range(-12,12,4):
        cell(x,-8,23,2,1,2,25)
        cell(x+1,-8,25,2,1,1,26)
    for x in (-7,3):
        cell(x,-4,26,4,8,9,17)
        cell(x-1,-5,35,6,10,2,18)
        cell(x,-5,28,4,1,5,29)


def piston():
    cell(-8,-6,0,16,12,2,19)
    cell(-8,-6,2,16,12,1,25)
    for x in (-7,3):
        cell(x,-2,3,4,4,16,20)
        cell(x-1,-3,3,6,6,2,17)
    for x in range(-7,8,3):cell(x,-7,1,1,1,2,16)


def belt():
    for x in (-10,7):
        for y in (-5,3):
            cell(x,y,0,3,2,5,27)
    cell(-12,-6,5,24,12,2,17)
    for x in range(-12,12,3):cell(x,-5,7,2,10,1,19)
    for y in (-7,6):
        cell(-12,y,5,24,1,4,28)
        for x in (-11,-5,1,7):cell(x,y,9,3,1,1,25)


def feed():
    for x in (-7,5):
        for y in (-6,4):cell(x,y,0,2,2,10,17)
    cell(-7,-6,10,14,12,2,28)
    cell(-4,-4,7,8,8,3,19)
    for j in range(4):
        x,y=7+j,6+j
        for k in (-x,x-2):cell(k,-y,12+j*2,2,2*y,2,27+j%2)
        for k in (-y,y-2):cell(-x+2,k,12+j*2,2*x-4,2,2,25 if j==3 else 28)


def panel():
    cell(-6,-4,0,12,8,2,17)
    cell(-3,-2,2,6,4,6,28)
    cell(-6,-3,8,12,6,8,18)
    cell(-5,-4,11,7,1,4,16)
    for j in range(3):cell(-4+2*j,-5,11,1,1,j+1,30)
    for x in range(-5,4,2):cell(x,-4,9,1,1,1,20)
    cell(3,-4,12,2,1,2,24)
    cell(3,0,16,2,2,3,23)
    cell(3,0,19,2,2,1,26)


def skip():
    for x in (-8,5):cell(x,-6,0,3,12,1,17)
    cell(-10,-7,1,20,14,2,27)
    for x in (-10,9):cell(x,-7,3,1,14,8,29)
    for y in (-7,6):cell(-9,y,3,18,1,8,28)
    for x in range(-9,10,3):cell(x,-8,2,1,1,9,27)
    for x in (-11,9):cell(x,-8,11,2,16,1,25)
    for y in (-8,6):cell(-9,y,11,18,2,1,25)


items={
    frame:("Twin cylinder press","frame",None,(-3.83,2.79,0,0)),
    piston:("Striped press ram","piston",None,(0,2.79,0,0)),
    belt:("Roller conveyor","belt",(3,1,1.75),(3.83,2.79,0,0)),
    feed:("Stepped hopper","intake",(1.81,2.41,1.58),(-3.83,-2.79,0,0)),
    panel:("Cycle console","controls",(1.43,1.96,.79),(0,-2.79,0,0)),
    skip:("Scrap skip","bin",(2.47,1.47,1.73),(3.83,-2.79,0,0)),
}
proxies={
    "frame":[proxy(0,.1875,0,3.25,.375,2),proxy(0,3,0,3.25,.5,2)]+[proxy(s*1.375,1.5625,0,.5,2.375,1.625) for s in (-1,1)]+[proxy(s*.625,3.9375,0,.625,1.375,1) for s in (-1,1)],
    "piston":[proxy(0,.1875,0,2,.375,1.5)]+[proxy(s*.625,1.375,0,.5,2,.5) for s in (-1,1)],
}
route=[(-5.942,0),(5.916,0)]
