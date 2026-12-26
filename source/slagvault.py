"""Voxel Obsidian Sanctum. Hot fissures and sealed gates on a 125 mm grid."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","lava","sanctum"]
palette.extend("16142a 28233d 3f3853 615576 948393 522334 932a30 c94027 e7551a ff9424 ffc940 fff38b 213456 346479 43afa1 84efe5".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Obsidian Sanctum"
category="structure"


def gate():
    cell(-12,-2,0,24,4,24,16)
    for s in (-1,1):
        x=-12 if s<0 else 8
        cell(x,-4,0,4,2,21,18)
        cell(x,-5,0,4,1,4,19)
        cell(x+1,-5,6,2,1,13,22)
        cell(x+1,-6,10,2,1,5,25)
        for i in range(4):
            w=7-i
            cell(-w-1 if s<0 else 1,-3,1+i*5,w,1,5,17+i%2)
    cell(-1,-3,0,2,1,21,23)
    for i in range(7):
        w=4-abs(i-3)
        cell(-w,-4,9+i,2*w,1,1,25 if i%3 else 26)
    cell(-12,-4,21,24,2,3,19)
    for x in (-10,-5,0,5,10):
        cell(x-1,-4,24,2,2,2+abs(x)//5,17)


def vent():
    cell(-12,-12,0,24,24,2,17)
    for i in range(4):
        for j in range(4):
            x,y=-12+6*i,-12+6*j
            if i in (0,3) or j in (0,3):
                cell(x,y,2,6,6,2,18+(i+j)%2)
    cell(-6,-6,2,12,12,1,24)
    for i in range(5):
        cell(-5+i*2,-6,3,1,12,1,16)
    for x,y,h in [(-4,2,3),(0,-2,6),(4,1,4),(2,4,2)]:
        cell(x,y,3,1,2,h,25)
        cell(x,y,3+h,1,1,1,27)


def steps():
    for i in range(6):
        y=i*4-12
        cell(-12,y,0,24,4,2+i*2,18+i%2)
        for x in (-11,9):
            cell(x,y,2+i*2,2,4,1,23+i%3)


def altar():
    for z,w,d,h,c in [(0,10,7,2,18),(2,9,6,2,19),(4,6,4,5,17),(9,8,5,1,24),(10,9,6,2,16)]:
        cell(-w,-d,z,2*w,2*d,h,c)
    for s in (-1,1):
        for i in range(4):
            cell(4+i if s>0 else -7-i,-2,12+i*2,3,4,2,18+i%2)
    for i,w in enumerate([1,2,3,3,2,1]):
        cell(-w,-w,12+i*2,2*w,2*w,2,23+i//2)


def crack():
    cell(-12,-12,0,24,24,2,21)
    for i,x in enumerate([1,3,3,0,-3,-4,-2,1,1,-2,-2,0]):
        cell(-12,2*i-12,2,10+x,2,2,17+i%2)
        cell(x+2,2*i-12,2,10-x,2,2,18+i%2)
        cell(x-2,2*i-12,2,4,2,1,23+i%3)


def spikes():
    cell(-12,-4,0,24,8,3,17)
    for i,h in enumerate([9,16,12,20,14,7]):
        x=i*4-12
        cell(x,-3,3,4,6,h,18+i%2)
        cell(x+1,-4,4,2,1,h-3,22+i%3)
        cell(x+1,-2,h+3,2,4,3,17)
        cell(x+1,-1,h+6,1,2,2,25)


items={
    gate:("Sealed fire gate","crystal lock",(3,3,.87),(0,4.5,.5,0)),
    vent:("Grated lava vent","hot bars",(3,.5,3),(-3,1.5,0,0)),
    steps:("Ember stairs","six risers",None,(0,-1.5,0,180)),
    altar:("Shard altar","split horns",(2.25,1.5,1.5),(3,1.5,0,0)),
    crack:("Lava fissure","jagged stone",(3,.5,3),(0,1.5,0,0)),
    spikes:("Magma palisade","glowing spires",(3,2.25,1),(-3,4.5,0,0)),
}
proxies={"steps":[proxy(0,(i+1)*.125,1.25-.5*i,3,(i+1)*.25,.5) for i in range(6)]}
route=[(-5.81,4.396),(5.804,4.396)]
