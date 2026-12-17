"""Cinderthroat. Lava tube scenery."""
title="Cinderthroat   /   Basalt chamber"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["dungeon","cave"]
palette.extend("191829 2c293d 493546 73505b 9c3d39 de5430 ff8c27 ffd749 fff6a5 574478 795995 beb6ad".split())


def rock(x,y,z,r,h,c):
    pot(x,y,z,[(0,r*.894),(.253*h,r),(.824*h,r*.792),(h,r*.527)],c,7)


def flow():
    rock(0,0,0,1.237,.196,20)
    for i in range(6):
        x=(i-2.5)*.305
        h=.149+.021*cos(i*3.14)
        for j in range(5):
            y=.759-.331*j
            r=.211+.046*cos(i+j)
            rod((x,y,h+.182),(x+.037,y-.354,h+.11),r,16+(i+j)%3,8)
    for i in range(5):
        x=-.59+.327*i
        rod((x,.46,.503),(x+.131,.153,.472),.042,21,5)


def vent():
    pot(0,0,0,[(0,1.217),(.432,.895),(1.347,.616),(1.428,.553)],18,11)
    pot(0,0,1.407,[(0,.477),(.06,.476)],21,11)
    pot(0,0,1.464,[(0,.302),(.029,.298)],23,11)
    for i in range(11):
        a=2*pi*i/11
        x,y=cos(a),sin(a)
        rock(.562*x,.562*y,1.251,.189,.351+.122*sin(i*2.074),17+i%2)
        rod((.806*x,.806*y,.417),(.627*x,.627*y,1.369),.086,16+i%3,5)
        rock(.991*x,.991*y,.016,.184,.378,16)


def sulfur():
    for i in range(4):
        x,y,r=.278*i,.305*i,1.093-.163*i
        h=.187+.276*i
        pot(x-.417,y-.416,0,[(0,r),(h,r*.958)],18+i%2,10)
        for j in range(3):
            q=r*(1-.123*j)
            pot(x-.417,y-.416,h+.037*j,[(0,q),(.043,q)],(23,24,19)[j],10)
    for i in range(8):
        rock(.887+.207*cos(i),.174+.286*sin(i),0,.164,.314+.153*(i%3),23)


def throat():
    for s in [-1,1]:
        for i in range(5):
            x=1.696*s+.178*cos(i)
            y=(i-2)*.474
            h=2.872+.142*sin(i*3.771)
            pot(x,y,0,[(0,.467),(.356,.399),(h,.351)],16+i%3,6)
            rod((x,y,h-.292),(s*1.117,y,3.349),.429,17+i%2,6)
            if i in [0,4]:
                rod((s*.936,y,3.192),(0,y,3.674),.418,18,7)
            if i%2==0:
                rock(x+.211*s,y,0,.429,.781,18)
    for i in range(10):
        a=pi*i/5
        rock(1.017*cos(a),.961*sin(a),3.126,.386,.671+.203*cos(3*a),17+i%2)


def fumarole():
    rock(0,0,0,.984,.346,16)
    for i in range(5):
        a=i*2.399
        x,y=.277*(i**.5)*cos(a),.277*(i**.5)*sin(a)
        h=.673+.239*i
        pot(x,y,.196,[(0,.361),(.273,.288),(h,.156),(h+.081,.199)],18+i%2,7)
        pot(x,y,h+.273,[(0,.138),(.027,.138)],20,7)
        pot(x,y,h+.299,[(0,.104),(.018,.104)],16,7)


def raft():
    pot(0,0,0,[(0,.865),(.259,1.286),(.482,1.104)],16,9)
    for j in range(9):
        a=j*2*pi/9
        x,y=cos(a),sin(a)
        rod((.409*x,.409*y,.476),(1.075*x,1.075*y,.479),.036,25,5)
        rod((.972*x,.972*y,.317),(1.144*x,1.144*y,.756+.134*(j%3)),.136,25+j%2,5)
    pot(0,0,.477,[(0,.429),(.011,.411)],17,9)


items={
    throat:("Open skylight","basalt tube",None,(0,2.076,0,0)),
    flow:("Rope lava","cooling toes",(1.826,.445,1.853),(-2.136,-2.119,0,0)),
    vent:("Scoria cone","volcanic rim",(1.711,1.453,1.699),(-3.516,.095,0,0)),
    sulfur:("Sulfur terraces","mineral pools",(1.573,1.136,1.647),(2.678,-2.297,0,0)),
    fumarole:("Fumarole stacks","gas vents",(1.214,1.643,1.251),(1.479,-.151,0,0)),
    raft:("Obsidian disc","glass raft",(2.122,.487,2.126),(3.959,.653,0,0)),
}
proxies={"throat":[proxy(s*1.691,1.585,0,.997,3.17,2.543) for s in [-1,1]]+
         [proxy(0,3.414,s*.914,2.391,.742,.696) for s in [-1,1]]}
route=[(0,3.147),(0,-3.633)]
