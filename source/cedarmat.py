from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","dojo","training"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Dojo Modules"
category="structure"


def timber():
    for x in (-12,9):
        cell(x,-2,0,3,4,22,22)
        cell(x,-3,0,3,6,3,17)
        cell(x,-3,17,3,6,1,26)
    cell(-12,-2,18,24,4,4,22)
    cell(-12,-3,21,24,6,1,16)


def entry():
    timber()
    cell(-5,-3,18,10,1,3,17)
    for x in (-3,0,2):cell(x,-4,19,1,1,1,26)


def paper():
    timber()
    cell(-9,0,0,18,1,18,21)
    for x in (-7,-3,2,6):cell(x,-1,3,1,1,15,17)
    for z in (3,8,13):cell(-9,-2,z,18,1,1,17)
    cell(-9,-2,0,18,2,3,22)


def mats():
    cell(-12,-12,0,24,24,1,17)
    for j in range(4):
        for k in range(2):
            x,y=-12+12*k,-12+6*j
            cell(x,y,1,11,6,1,28+(j+k)%2)
            cell(x+11,y,1,1,6,1,27)


def sun():
    timber()
    cell(-9,0,0,18,1,18,21)
    cell(-5,-1,6,10,1,6,24)
    for z in (4,12):cell(-3,-1,z,6,1,2,24)
    for j in range(3):
        cell(-9,-2,2+j*2,7+3*j,1,1,28)
    cell(-9,-1,0,18,1,2,17)
    cell(-9,-1,2,2,1,5,22)


def cubbies():
    timber()
    cell(-9,1,0,18,1,18,18)
    for z in (0,5,10,15):
        cell(-9,-3,z,18,5,1,22)
    for x in (-4,3):cell(x,-3,0,1,5,16,22)
    for x,z,c in ((-8,1,21),(-2,6,25),(5,11,30)):
        cell(x,-3,z,3,3,2,c)


def awning():
    cell(-12,-3,0,24,6,2,22)
    for j in range(5):
        cell(-12,-8+j*2,j+1,24,3,1,17+j%2)
        for x in (-11,-5,1,7):cell(x,-8+j*2,j,2,3,1,16)
    cell(-12,1,5,24,2,2,17)


items={
    entry:("Gilt lintel entrance","entry",None,(-3,2.735,0,0)),
    paper:("Paper screen bay","paper",(3,2.75,.469),(0,2.735,0,0)),
    mats:("Training mat field","floor",(3,.25,3),(3,2.735,0,0)),
    sun:("Sunrise mural","mural",(3,2.75,.481),(-3,-2.735,0,0)),
    cubbies:("Belt cubbies","storage",(3,2.75,.625),(0,-2.735,0,0)),
    awning:("Stepped eaves","eaves",(3,.702,1.012),(3,-2.735,0,0)),
}
proxies={"entry":[proxy(s*1.3125,1.125,0,.375,2.25,.5) for s in (-1,1)]+[proxy(0,2.5,0,3,.5,.625)]}
route=[(-5.171,0),(5.171,0)]
