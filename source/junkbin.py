from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","reclamation","industrial"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)



title="Voxel Salvage Appliances"
category="equipment"


def tv():
    cell(-5,-3,0,10,6,1,16)
    cell(-6,-4,1,12,7,7,18)
    cell(-4,3,2,8,2,5,17)
    cell(-5,-5,2,8,1,1,27)
    cell(-5,-5,3,1,1,1,27)
    cell(1,-5,3,2,1,1,27)
    cell(-5,-5,4,8,1,3,27)
    cell(-4,-5,3,5,1,1,30)
    for z in (3,5):cell(4,-5,z,1,1,1,25)
    cell(-1,-1,8,2,2,1,16)
    for i in range(3):
        for x in (-i-2,i):cell(x,-1,9+i,2,1,1,20)


def washer():
    cell(-5,-4,0,10,9,11,20)
    cell(-5,-5,9,10,1,1,18)
    cell(-5,-5,10,7,1,1,18)
    cell(2,-5,10,2,1,1,29)
    cell(-3,-5,2,6,1,1,17)
    cell(-3,-5,7,6,1,1,17)
    for x in (-3,2):cell(x,-5,3,1,1,4,17)
    for x in (-4,3):cell(x,-5,3,1,1,4,18)
    cell(-2,-5,3,4,1,3,27)
    cell(-2,-5,6,3,1,1,29)


def radio():
    cell(-6,-2,0,12,4,6,23)
    cell(-5,-3,1,6,1,4,17)
    for x in (-5,-3,-1):cell(x,-4,1,1,1,4,19)
    cell(2,-3,4,3,1,1,26)
    for x in (2,4):cell(x,-3,1,1,1,2,16)
    for x in (-4,3):cell(x,-1,6,1,2,2,17)
    cell(-4,-1,8,8,2,1,18)
    cell(5,0,6,1,1,5,20)


def oven():
    cell(-6,-4,0,12,8,7,18)
    for z in (1,5):cell(-5,-5,z,8,1,1,16)
    for x in (-5,2):cell(x,-5,2,1,1,3,16)
    cell(-4,-5,2,6,1,3,27)
    cell(4,-5,4,1,1,2,30)
    cell(4,-5,1,1,1,2,25)
    for x in (-5,1):
        cell(x,-2,7,4,4,1,16)
        cell(x+1,-1,8,2,2,1,17)


def fan():
    cell(-4,-3,0,8,6,1,29)
    cell(-1,0,1,2,2,6,27)
    cell(-2,0,5,4,4,4,28)
    cell(-5,-2,2,10,2,1,29)
    cell(-5,-2,11,10,2,1,29)
    for x in (-5,4):cell(x,-2,3,1,2,8,29)
    cell(-1,-3,6,2,3,2,25)
    for i in (-1,1):
        cell(-1,-2,8 if i==1 else 3,2,1,3,20)
        cell(1 if i==1 else -4,-2,6,3,1,2,20)


def vacuum():
    cell(-3,-4,0,6,8,2,17)
    for x in (-5,3):cell(x,0,0,2,4,4,16)
    cell(-3,-3,2,6,7,4,25)
    cell(-2,-2,6,4,4,2,18)
    cell(-1,-5,2,2,2,2,27)
    cell(1,-5,3,4,1,1,27)
    cell(4,-5,4,1,1,6,19)
    cell(3,-5,10,2,1,1,16)


items={
    tv:("Aerial television","television",(1.5,1,.98),(-2.51,1.89,0,0)),
    washer:("Front load washer","laundry",(1.25,1.375,1.125),(0,1.89,0,0)),
    radio:("Portable receiver","radio",(1.5,.75,.5),(2.51,1.89,0,0)),
    oven:("Countertop oven","cooker",(1.5,.875,1),(-2.51,-1.89,0,0)),
    fan:("Desk fan","ventilation",(.84,1.434,.489),(0,-1.89,0,0)),
    vacuum:("Canister vacuum","cleaning",(.91,.746,.93),(2.51,-1.89,0,0)),
}
route=[(-4,0),(4,0)]
