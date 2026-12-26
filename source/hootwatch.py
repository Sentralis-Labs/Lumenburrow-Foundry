"""Voxel Owl Guards. Static sentries on an eighth metre grid."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","owl","fortress"]
palette.extend("271e32 493036 744237 9f5f39 bd8041 e4ac59 f5d399 fff4d2 193c41 286250 52924d 9bcc53 a92b44 ef5940 ffb630 8694a0".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Owl Guards"
category="animal"


def head(z,c,look=0,shut=False):
    cell(-5,-4,z,10,8,6,c)
    cell(-4,-3,z+6,8,6,1,c)
    cell(-1,-6,z,2,2,2,30)
    for x in (-5,3):
        cell(x,-2,z+6,2,3,2,c)
    for x in (-4,0):
        cell(x,-5,z+1,4,1,4,22)
        if shut:
            cell(x,-6,z+2,4,1,1,17)
        else:
            cell(x+1+look,-6,z+2,2,1,2,16)
            cell(x+1+look,-7,z+3,1,1,1,23)


def body(h,c):
    for x in (-4,1):
        cell(x,-3,0,3,5,2,21)
        for j in (0,2):
            cell(x+j,-4,0,1,1,1,30)
    cell(-4,-3,2,8,6,h,c)
    cell(-3,-4,3,6,1,h-2,22)
    for j in range((h-3)//2):
        cell(-2+j%2,-5,4+2*j,3,1,1,20)
    cell(-3,3,2,6,2,3,17)
    head(h+2,c)


def sentinel():
    body(8,18)
    for x in (-6,4):
        cell(x,-2,3,2,5,6,17)
        cell(x,-3,4,2,1,2,19)
    cell(6,-1,0,1,1,18,20)
    cell(5,-2,18,3,3,2,31)
    cell(6,-1,20,1,1,2,23)


def herald():
    body(6,19)
    for x in (-7,4):
        cell(x,-3,3,3,5,5,28)
    cell(-7,-4,4,3,1,3,18)
    cell(-5,-8,5,1,4,1,21)
    cell(-6,-9,4,3,1,3,21)
    cell(-7,-11,3,5,2,5,30)
    cell(-6,-12,4,3,1,3,17)
    cell(-2,0,15,4,2,2,28)
    cell(-1,0,17,2,3,3,29)


def scout():
    for x in (-3,1):
        cell(x,-1,0,2,3,2,30)
    cell(-4,-3,2,8,7,5,19)
    cell(-3,4,2,6,4,2,18)
    head(7,19,1)
    for j in range(3):
        x=4+j*4
        for a in (x,-x-4):
            cell(a,j-2,4+j,4,6,2,18+j)
            for k in (0,2):
                cell(a+k,4+j,4+j,2,2+k,1,17)


def medic():
    body(7,20)
    for x in (-6,4):
        cell(x,-3,4,2,6,4,18)
    cell(-4,-8,2,8,3,5,24)
    cell(-4,-9,6,8,1,1,25)
    cell(-2,-9,4,4,1,1,23)
    cell(-1,-9,3,2,1,1,23)
    cell(-1,-9,5,2,1,1,23)
    for x in (-5,4):
        cell(x,-6,4,1,3,2,17)


def keeper():
    body(9,17)
    cell(-6,-2,4,2,5,6,18)
    cell(4,-2,7,5,4,3,19)
    cell(8,-1,4,1,1,3,16)
    cell(6,-2,3,5,3,1,17)
    cell(7,-2,1,3,3,2,30)
    cell(6,-2,0,5,3,1,16)
    cell(-5,-4,19,10,8,1,25)
    cell(-3,-2,20,6,4,2,24)
    cell(-1,-1,22,2,2,2,30)


def doze():
    cell(-6,-3,0,12,7,2,18)
    cell(-5,-2,2,10,5,1,20)
    for x in (-4,1):
        cell(x,-3,3,3,5,1,21)
    cell(-4,-3,4,8,6,4,17)
    head(8,18,0,True)
    for x in (-6,4):
        cell(x,-4,3,2,7,5,19)
    cell(-6,-5,5,12,1,3,28)
    cell(2,-6,2,2,1,6,29)


items={
    sentinel:("Pike sentry","polearm lookout",(1.364,2.173,1.212),(-3.63,2.106,0,0)),
    herald:("Trumpet herald","horn plume",(1.514,2.168,1.317),(0,2.406,0,0)),
    scout:("Gliding scout","wings open",None,(3.7,2.406,0,0)),
    medic:("Field healer","kit bag",(1.442,1.894,1.499),(-3.63,-2.388,0,0)),
    keeper:("Lantern keeper","night light",None,(0,-2.388,0,0)),
    doze:("Sleepy watch","perch scarf",(1.451,1.754,1.231),(3.7,-2.388,0,0)),
}
proxies={
    "keeper":[proxy(0,1.248,0,1.33,2.496,1.28),proxy(1.018,.617,0,.68,1.234,.456)],
    "scout":[proxy(0,.864,0,1.25,1.728,1.39)]+[proxy(s*1.3125,.733,-.213,1.375,.418,.731) for s in (-1,1)],
}
route=[(-6.23,0),(6.245,0)]
