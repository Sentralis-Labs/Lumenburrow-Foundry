"""Cartoon Tide Pool Playground. Sea glass paths and giant seashells."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("251945 683692 b06bd5 f97fbc e93854 fe7044 ffa437 ffd85c 166488 16a9ba 57dfc3 a2fbda f2ac83 ffe49b fff8da ffffff".split())
theme=["cartoon","tide","pool"]


def pearl(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.364*r),(.621*h,.917*r),(1.184*h,r),(1.784*h,.723*r),(2*h,.282*r)],c,n)

title="Cartoon Tide Pool Playground"
category="structure"


def fan(x,y,z,r,c):
    for i in range(-3,4):
        t=i*.352
        dx,dz=r*sin(t),r*cos(t)
        rod((x,y,z),(x+dx,y,z+dz),r*.191,c+i%2,8)
        pearl(x+dx,y,z+dz,r*.197,r*.191,c+i%2,6)
    pearl(x,y-.133*r,z+.173*r,.329*r,.283*r,30)


def arch():
    for s in (-1,1):
        x=s*1.286
        pot(x,0,0,[(0,.354),(.197,.407),(.457,.271),(2.143,.266),(2.461,.369)],25,10)
        for j in range(5):
            pot(x,0,.494+.316*j,[(0,.305),(.172,.305)],26,9)
    rod((-1.493,0,2.423),(1.493,0,2.423),.232,24,10)
    fan(0,-.064,2.435,1.117,18)


def seat():
    pot(0,0,0,[(0,.534),(.287,.704),(.444,.689)],18,12)
    pearl(0,-.086,.456,.618,.122,19,12)
    fan(0,.461,.386,.938,20)


def path():
    box(0,0,.105,3,2.4,.21,25)
    for i in range(3):
        x=i-1
        pot(x,.08*(-1)**i,.203,[(0,.493),(.071,.491),(.097,.438)],29,10)
    for s in (-1,1):
        for j in range(7):
            pearl((j-3)*.411,.958*s,.237,.146,.142,22+j%2,6)


def shell():
    pot(0,0,0,[(0,.879),(.171,1.021),(.322,.974)],21,12)
    pearl(0,0,.402,.722,.194,29,10)
    pearl(0,-.103,.937,.444,.468,30,10)
    fan(0,.637,.385,1.34,18)


def fountain():
    pot(0,0,0,[(0,1.042),(.354,1.233),(.441,1.196)],24,14)
    pot(0,0,.431,[(0,1.113),(.072,1.113)],26,14)
    pot(0,0,.481,[(0,.347),(.592,.289),(.793,.416)],20,10)
    for i in range(6):
        t=i*pi/3
        x,y=cos(t),sin(t)
        rod((0,0,1.173),(.509*x,.509*y,1.489),.126,25,7)
        pearl(.525*x,.525*y,1.494,.146,.147,27)
        rod((.525*x,.525*y,1.494),(.867*x,.867*y,1.112),.108,26,7)
        pearl(.878*x,.878*y,1.101,.132,.154,27)
    pearl(0,0,1.37,.311,.299,23,9)


def coral():
    pot(0,0,0,[(0,.421),(.208,.487),(.345,.352)],17,9)
    for j in range(-2,3):
        x=.344*j
        z=1.864-.236*abs(j)
        rod((0,0,.197),(x,0,z*.73),.138,20+j%2,8)
        rod((x,0,z*.68),(x,0,z),.134,20+j%2,8)
        pearl(x,0,z,.177,.188,23,7)
        if j:
            rod((x*.8,0,z*.622),(x,-.309,z*.771),.111,20,7)
            pearl(x,-.309,z*.771,.127,.149,19,6)


items={
    arch:("Scallop gate","shell entrance",None,(-3.7,2.413,0,0)),
    fountain:("Splash crown","water spray",None,(0,2.413,0,0)),
    coral:("Candy coral","tipped branches",(1.477,1.577,.633),(3.7,2.413,0,0)),
    shell:("Pearl treasure","open shell",(2.021,1.419,1.689),(-3.7,-2.413,0,0)),
    path:("Sandy stepping path","shallow stones",(3,.3,2.4),(0,-2.413,0,0)),
    seat:("Fan shell seat","bench cushion",None,(3.7,-2.413,0,0)),
}
proxies={"fountain":[proxy(0,.25,0,2.256,.5,2.256),proxy(0,1.042,0,.678,1.084,.678)],"seat":[proxy(0,.276,0,1.362,.552,1.238),proxy(0,.957,-.461,1.553,.81,.272)],"arch":[proxy(s*1.286,1.089,0,.719,2.178,.756) for s in (-1,1)]+[proxy(0,2.49,0,3.05,.61,.444)]}
route=[(-5.96,0),(5.97,0)]
