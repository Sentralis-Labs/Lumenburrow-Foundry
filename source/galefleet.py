from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","offshore","wind"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)



def bounds(x,y,z,w,d,h):
    return proxy((2*x+w)/16,(2*z+h)/16,-(2*y+d)/16,w/8,h/8,d/8)

title="Voxel Offshore Service Vessels"
category="vehicle"


def hull(w,l,c):
    cell(1-w,2-l,0,2*w-2,2*l-3,3,17)
    cell(-w,2-l,3,w*2,2*l-2,2,c)
    cell(1-w,1-l,2,w*2-2,1,3,c)
    cell(2-w,-l,3,w*2-4,1,2,c)
    cell(1-w,2-l,5,w*2-2,2*l-3,1,19)
    for s in (-1,1):
        for j in (-4,2,7):cell(-w-1 if s<0 else w,j,3,1,2,2,16)


def cabin(y,z,w):
    cell(-w,y,z,w*2,6,3,21)
    cell(-w,y,z+3,w*2,6,2,27)
    for x in range(1-w,w,3):cell(x,y-1,z+3,1,1,2,30)
    cell(-w-1,y-1,z+5,w*2+2,8,1,21)
    cell(-1,y+3,z+6,2,2,4,17)
    cell(-3,y+3,z+10,6,1,1,20)
    cell(0,y+3,z+11,1,1,1,24)


def crew():
    for x in (-6,3):
        cell(x,-9,0,3,20,3,17)
        cell(x,-11,3,3,22,2,29)
    cell(-6,-9,5,12,19,1,19)
    cabin(-7,6,4)
    for x in (-4,1):
        cell(x,1,6,3,7,1,25)
        for k in range(3):cell(x,2+2*k,7,3,1,2,26)


def crane():
    cell(-7,-12,0,14,24,4,17)
    cell(-7,-12,4,14,24,2,25)
    cabin(5,6,4)
    cell(-3,-6,6,6,6,3,18)
    cell(-2,-5,9,4,4,8,26)
    for j in range(7):
        cell(-1,-5-j,16+j,2,3,2,25 if j%2 else 26)
    cell(-1,-12,23,2,2,1,17)
    cell(0,-12,13,1,1,10,17)
    cell(-1,-12,11,2,1,2,24)


def tug():
    hull(6,10,24)
    cabin(-4,6,3)
    for x in (-4,2):
        cell(x,4,6,2,2,5,16)
        cell(x,4,12,2,2,1,16)
        cell(x,4,11,2,2,1,26)
    cell(-3,7,6,6,2,1,18)
    cell(-2,7,7,4,2,2,26)
    cell(-4,-11,4,8,1,2,16)


def cable():
    hull(7,13,28)
    cabin(-9,6,5)
    for x in (-5,4):
        cell(x,1,6,1,8,2,25)
        cell(x,1,13,1,8,2,25)
        cell(x,-1,8,1,12,5,25)
    cell(-4,1,7,8,8,7,27)
    for x in (-3,-1,1,3):cell(x,0,8,1,10,5,30)
    cell(-3,10,6,6,2,3,18)


def survey():
    hull(5,12,22)
    cabin(-3,6,3)
    cell(-2,6,6,4,4,4,18)
    cell(-3,5,10,6,6,3,21)
    cell(-2,6,13,4,4,2,20)
    cell(-1,-9,6,2,2,5,26)
    cell(-3,-9,11,6,2,1,21)
    for x in (-3,2):cell(x,-9,12,1,2,1,29)


def supply():
    hull(7,14,23)
    cabin(-11,6,5)
    for x in (-6,0):
        for y in (-2,6):
            c=24 if x else 28
            cell(x,y,6,6,7,5,c)
            for u in (0,4):cell(x+u,y,11,1,7,1,21)
    cell(-5,5,11,4,7,3,26)


items={
    crew:("Crew catamaran","crew",(1.426,1.343,2.523),(-2.801,2.739,0,0)),
    crane:("Service crane barge","barge",(1.75,1.429,3),(0,2.739,0,0)),
    tug:("Turbine harbor tug","tug",(1.578,1.426,2.397),(2.801,2.739,0,0)),
    cable:("Cable laying vessel","cable",(1.681,1.624,3.166),(-2.801,-2.739,0,0)),
    survey:("Survey launch","survey",(1.171,1.418,2.931),(0,-2.739,0,0)),
    supply:("Supply ship","supply",(1.698,1.5,3.36),(2.801,-2.739,0,0)),
}
route=[(-4.735,0),(4.773,0)]
