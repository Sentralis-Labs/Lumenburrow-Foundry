"""Flintbend. Two metre trail units around a hillside loop."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
palette.extend("433b43 645660 857878 a09787 b8ad97 d8c39c 624136 996343 7b8551".split())
title="Flintbend   /   Hillside trail"
theme=["rural","mountain"]
category="structure"
sides=(-1,1)


def ramp():
    def slope(x,y,w,d,t,c):
        loft([[(x+i*w,y+j*d,h+.3*(y+j*d)*k) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for h,k in [(0,0),(t,1)]],c)
    slope(0,0,1,1,.482,17)
    for j in range(5):
        y=(j-2)*.4
        pivot=.26*(-1)**j
        for a,b in ((-.994,pivot-.009),(pivot+.009,.994)):
            slope((a+b)/2,y,(b-a)/2,.194,.5,18+(j+int(a>0))%3)


def stair():
    for j in range(5):
        h=.32+j*.12
        y=(j-2)*.4
        box(0,y,(h-.086)/2,2,.4,h-.086,17)
        for s in sides:
            box(s*.501,y,h-.049,.998,.4,.098,19+j%2)


def lookout():
    box(0,0,.318,4,2,.636,17)
    for j in range(8):
        box((j-3.5)*.5,0,.711,.489,2,.178,19+j%2)
    for k in range(5):
        x=k-2
        box(x*.911,.814,.957,.262,.279,.368,18)
        box(x*.911,.814,1.145,.307,.31,.101,21)
    for s in sides:
        box(s*.91,.819,.984,1.812,.179,.179,18)


def landing():
    box(0,0,.048,4,2,.096,17)
    for j in range(4):
        for k in range(3):
            box((j-1.5), (k-1)*2/3,.142,.983,.651,.116,18+(j+2*k)%3)
    for j in range(7):
        box((j-3)*.541,-.897,.271,.516,.203,.165,24 if j%3==0 else 17)


def rail():
    for j in (-1,0,1):
        y=j*.835
        box(0,y,.639+.15*y,.124,.127,1.278+.3*y,22)
        box(0,y,1.17+.3*y,.143,.146,.093,16)
    for h in (.668,1.042):
        rod((0,-.937,h-.2811),(0,.937,h+.2811),.083,23)


def cairn():
    for j,r in enumerate((.329,.268,.229,.134,.083)):
        pot(.039*(-1)**j,0,.174*j,[(0,.81*r),(.081,r),(.185,.696*r)],17+j,7)
    box(.043,-.21,.436,.083,.065,.061,8)


items={
    ramp:("Inclined flags","slope path",None,(-1,0,0,0)),
    stair:("Stone stairs","steps tread",None,(1,0,0,0)),
    lookout:("Upper lookout","turn parapet",None,(0,2,0,0)),
    landing:("Lower apron","turn kerb",None,(0,-2,0,0)),
    rail:("Rising guardrail","fence timber",(.15,1.44,1.921),(-1.901,0,0,0)),
    cairn:("Trail cairn","rock marker",(.472,.816,.461),(1.693,2.033,.8,0)),
}
proxies={
    "ramp":[proxy(0,(.23+.06*j)/2,.9-.2*j,2,.23+.06*j,.2) for j in range(10)],
    "stair":[proxy(0,(.32+.12*j)/2,.8-.4*j,2,.32+.12*j,.4) for j in range(5)],
    "lookout":[proxy(0,.4,0,4,.8,2),proxy(0,1,-.81,3.922,.4,.294)],
    "landing":[proxy(0,.1,0,4,.2,2),proxy(0,.28,.89,3.781,.16,.199)],
}
route=[(-1,-2),(1,-2)]
route_height=1.73
