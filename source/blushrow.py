"""Cozy Peach Orchard. Soft fruit, split leaf motifs and picking aids."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("482835 794139 a45a43 c17d4c e3ac6b ffdb93 fff1cc a33554 da545e f88962 ffb976 ffcccc 2b6156 52955e 9abc58 75ccb0".split())
theme=["cozy","peach","orchard"]


def plum(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(i*2*pi/n),y+d*r*sin(i*2*pi/n),z+h*t) for i in range(n)] for r,t in [(.39,0),(1,.49),(.76,.88),(.29,1)]],c)


def leaves(x,y,z,r):
    for s in (-1,1):
        rod((x,y,z),(x+.781*r*s,y,z+.538*r),.302*r,29 if s<0 else 30,6)


title="Cozy Peach Orchard"
category="structure"
categories={"tree":"vegetation","potting":"vegetation","spray":"vegetation","sling":"furniture"}


def tree():
    pot(0,0,0,[(0,.423),(.331,.236),(1.534,.186)],17,7)
    for i in range(3):
        a=2*pi*i/3+.177
        x,y=.641*cos(a),.641*sin(a)
        z=1.561+.249*i
        rod((0,0,.936),(x,y,z+.221),.136,18,5)
        pot(x,y,z-.331,[(0,.331),(.512,.833),(1.286,.435)],28+i,6)
        pot(x,y-.568,z-.237,[(0,.091),(.233,.214),(.425,.116)],24+i,6)


def spray():
    pot(0,0,0,[(0,.077),(.158,.054)],17,7)
    rod((0,0,.109),(.326,0,.93),.038,18,5)
    for i in range(3):
        x=.072+.101*i
        z=.293+.254*i
        d=.247*(-1)**i
        rod((x,0,z),(x+d,0,z+.106),.031,19)
        for j in range(3):
            a=j*2*pi/3
            rod((x+d,0,z+.106),(x+d+.107*cos(a),-.042,z+.106+.107*sin(a)),.059,27,4)
        rod((x+d,0,z+.106),(x+d,-.089,z+.106),.049,25)


def fan():
    for s in (-1,1):
        pot(1.265*s,0,0,[(0,.091),(2.146,.073)],17,8)
        plum(s*1.265,0,2.104,.128,.128,.204,25)
    for i in range(3):
        box(0,0,.473+i*.697,2.645,.062,.098,19)
    pot(0,-.076,0,[(0,.154),(.536,.092)],18,7)
    for i in range(-2,3):
        rod((0,-.079,.286),(.551*i,-.106,1.899),.048,17,6)
        for j in range(2):
            z=1.127+.536*j
            x=.551*i*(z-.286)/1.613
            plum(x,-.172,z-.085,.138,.133,.239,25+(i+j)%2,6)
        leaves(.551*i,-.102,1.886,.196)


def potting():
    pot(0,0,0,[(0,.247),(.446,.35),(.472,.396),(.559,.368)],23,9)
    pot(0,0,.549,[(0,.319),(.037,.311)],17,8)
    rod((0,0,.527),(0,0,1.219),.031,18,6)
    for j in range(3):
        leaves(0,0,.681+j*.249,.352-j*.038)
    plum(0,-.057,.924,.153,.141,.268,25,7)


def ladder():
    for s in (-1,1):
        rod((.489*s,-.361,.07),(.341*s,.086,2.193),.067,18,8)
        rod((.489*s,.674,.07),(.341*s,.086,2.193),.062,28,8)
        for y in (-.361,.674):
            pot(.489*s,y,0,[(0,.099),(.161,.083)],28,8)
    for j in range(6):
        z=.257+.351*j
        box(0,-.367+.21*z,z,1.045-.143*z,.218,.087,20)
    rod((-.403,.086,2.171),(.403,.086,2.171),.108,25,8)


def sling():
    pot(0,0,0,[(0,.246),(.192,.407),(.462,.368),(.51,.409)],31,12)
    pot(0,0,.493,[(0,.416),(.061,.421)],22,12)
    for s in (-1,1):
        rod((s*.386,0,.457),(s*.193,0,.971),.042,18,6)
        plum(s*.158,-.066,.537,.18,.156,.254,25 if s<0 else 24)
    rod((-.222,0,.956),(.222,0,.956),.059,17,8)
    leaves(0,-.359,.249,.176)


items={
    tree:("Peach tree","blushing crown",(.556,1.573,.547),(-3.887,2.886,0,0)),
    spray:("Flowering spur","peach blossom",None,(-3.433,-1.919,0,0)),
    fan:("Fan espalier","trained fruit",(2.654,2.149,.322),(.247,2.028,0,0)),
    potting:("Peach nursery pot","terracotta",(.721,.562,.707),(-.987,-1.668,0,0)),
    ladder:("Orchard ladder","mint brace",(.966,2.226,.953),(3.636,1.941,0,0)),
    sling:("Picking sling","padded rim",None,(2.046,-2.038,0,0)),
}
route=[(-6.175,0),(5.972,0)]
