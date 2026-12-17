"""Leafstep. Hillside tea garden."""
title="Leafstep   /   Tea terraces"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("513737 85513c b8794a d9a758 efe493 263f39 386443 599245 88b948 c8dd65 636065 a09a83".split())
category="structure"


def beam(x,y,z,h):
    pot(x,y,z,[(0,.062),(h,.062)],18,7)
    for i in range(1,int(h/.42)+1):
        pot(x,y,z+i*.406,[(0,.07),(.038,.07)],19,7)


def hedge():
    for i in range(5):
        x=(i-2)*.576
        beam(x,0,0,.677)
        for s in [-1,1]:
            y=s*.218
            pot(x,y,.382,[(0,.239),(.254,.418),(.502+.024*sin(3*i+s),.355),(.602,.197)],22+(i+(s>0))%2,7)
            for j in [-1,1]:
                rod((x,y,.874),(x+.217*j,y+s*.117,1.126-.047*((i+j+s)%3)),.093,24+(s==j),4)


def bank():
    box(0,0,.574,3,2.144,1.148,17)
    box(0,0,1.164,3,2.144,.072,22)
    for i in range(5):
        for j in range(3):
            box((i-2)*.6,-1.077,.199+.381*j,.589,.168,.369,26+int((i*7+j*3)%5==1))


def stair():
    for i in range(6):
        y=(i-2.5)*.357
        box(0,y,.1*(i+1)-.027,1.211,.357,.2*(i+1)-.054,26)
        box(0,y-.009,.2*(i+1)-.041,1.213,.375,.082,27)
    for s in [-1,1]:
        for i in [0,5]:
            beam(s*.568,(i-2.5)*.357,.2*(i+1),.987)
        rod((.568*s,-.991,1.091),(.568*s,.991,2.201),.058,18,7)


def pannier():
    pot(0,0,0,[(0,.221),(.676,.397),(.676,.352),(.053,.188)],19,10)
    for i in range(7):
        r=.242+i*.025
        for j in range(10):
            a,b=j*pi/5,(j+1)*pi/5
            rod((r*cos(a),r*sin(a),.046+i*.094),(r*cos(b),r*sin(b),.046+i*.094),.018,18,4)
    for s in [-1,1]:
        for a,b in [((.121*s,.321,.559),(.158*s,.472,.283)),((.158*s,.472,.283),(.116*s,.254,.106))]:
            rod(a,b,.034,16,6)


def shade():
    for s in [-1,1]:
        for t in [-1,1]:
            beam(1.24*s,.748*t,0,2.603)
        box(0,.748*s,2.46,2.836,.103,.105,17)
    for i in range(17):
        box((i-8)*.169,0,2.556,.116,1.936,.089,18+i%2)


def chute():
    for s in [-1,1]:
        beam(.334*s,-1.349,0,.684)
        beam(.334*s,1.349,0,1.764)
    for i in range(9):
        x=(i-4)*.086
        z=.131 if abs(i-4)==4 else 0
        rod((x,-1.5,.416+z),(x,1.5,1.616+z),.069 if z else .056,18+i%2,7)
    for y in [-1.349,1.349]:
        box(0,y,.934+y*.4,.837,.118,.094,17)


items={
    hedge:("Plucking row","tea bushes",(2.998,.925,1.096),[(-2.112,1.437,1.2,0),(2.112,1.437,1.2,0)]),
    bank:("Terrace bench","stone retaining wall",(3,1.2,2.144),[(-2.112,1.501,0,0),(2.112,1.501,0,0)]),
    stair:("Bamboo stairs","garden steps",None,(0,1.501,0,0)),
    pannier:("Picking pannier","woven basket",(.608,.678,.641),(-1.163,-1.085,0,0)),
    shade:("Lath shade","bamboo screen",None,(-2.112,1.501,1.2,0)),
    chute:("Leaf chute","bamboo slide",(.816,1.185,2.811),(2.126,-1.244,0,0)),
}
proxies={"shade":[proxy(s*1.24,1.3015,t*.748,.125,2.603,.125) for s in [-1,1] for t in [-1,1]],
         "stair":[proxy(0,(i+1)*.1,(2.5-i)*.357,1.211,.2*(i+1),.357) for i in range(6)]}
route=[(0,2.631),(0,.033)]
