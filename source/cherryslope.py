"""Highland Coffee Garden. Nursery to bearing branch."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("342333 563136 824036 ac6945 d39257 f8cf8a fff0c4 163d3e 206050 458251 86ab49 b4cc61 902134 d93532 f87945 507984".split())
theme=["coffee","highland","farm"]
title="Highland Coffee Garden"
category="vegetation"
categories={"shade":"structure","tray":"furniture"}


def leaf(x,y,z,a,r,c):
    dx,dy=cos(a)*r,sin(a)*r
    loft([[(x+dx*t-dy*w,y+dy*t+dx*w,z+r*(h+k)) for w,k in [(b,0),(0,.048),(-b,0),(0,-.048)]] for t,b,h in [(0,.05,0),(.52,.28,.15),(1,.032,-.025)]],c)


def spray(x,y,z,a,c):
    for i in (-1,1):
        u=a+i*.64
        pot(x+.192*cos(u),y+.192*sin(u),z-.088,[(0,.061),(.118,.327),(.257,.054)],c+(i==1),4)


def red():
    rod((0,0,0),(0,0,1.863),.086,17,4)
    for i in range(4):
        a=i*2.409
        z=.573+.38*i
        x,y=.557*cos(a),.557*sin(a)
        rod((0,0,z),(x,y,z+.112),.038,18)
        spray(x,y,z+.112,a,24+i%2)
        pot(x*.75,y*.75,z-.123,[(0,.061),(.123,.119),(.222,.054)],28+i%2,3)


def shoot():
    pot(0,0,0,[(0,.169),(.335,.225),(.39,.192)],16,6)
    rod((0,0,.311),(0,0,.881),.026,19)
    for i in range(6):
        leaf(0,0,.427+.081*i,i*2.264,.322-i*.018,24+i//2)


def flower():
    pot(0,0,0,[(0,.064),(.074,.041)],24,5)
    rod((0,0,.037),(.06,0,.427),.025,24)
    for i in range(5):
        a=i*2*pi/5
        leaf(.06,0,.421,a,.243,22)
    for i in range(3):
        leaf(.036,0,.241,i*2.094,.392,25)
    pot(.06,0,.402,[(0,.066),(.099,.037)],21,6)


def shade():
    for s in (-1,1):
        for t in (-1,1):
            box(s*1.57,t*.992,1.26,.13,.14,2.52,18)
        box(s*1.57,0,2.466,.166,2.465,.146,20)
    for i in range(12):
        box(0,(i-5.5)*.213,2.568,3.579,.14,.089,23+i%3)


def tray():
    box(0,0,.058,1.331,.775,.116,18)
    for x in (-.464,0,.464):
        for y in (-.181,.181):
            pot(x,y,.109,[(0,.123),(.263,.169)],17,6)
            rod((x,y,.312),(x,y,.54),.016,24)
            for a in (0,pi):
                leaf(x,y,.531,a,.179,26 if x else 27)


def cluster():
    rod((0,0,0),(0,0,.687),.044,18)
    for i in range(7):
        a=i*2.38
        pot(.116*cos(a),.116*sin(a),.021+i*.069,[(0,.047),(.128,.127),(.239,.046)],28+i%3,5)
    for a in (.4,3.55):
        leaf(0,0,.663,a,.447,24)


items={
    red:("Coffee tree","ripening cherries",(.241,1.754,.25),(-3.702,2.12,0,0)),
    shoot:("Bagged seedling","nursery stock",None,(-3.44,-1.829,0,0)),
    flower:("Coffee blossom","white petals",None,(-1.992,-1.711,0,0)),
    shade:("Slatted shade","cooling shelter",None,(1.814,2.601,0,0)),
    tray:("Nursery flat","six starts",(1.317,.378,.76),(2.72,-1.682,0,0)),
    cluster:("Coffee cherry spray","fruit cluster",None,(.628,-1.969,0,0)),
}
proxies={"shade":[proxy(1.57*s,1.26,.992*t,.13,2.52,.14) for s in (-1,1) for t in (-1,1)]+[proxy(0,2.511,0,3.58,.23,2.5)]}
route=[(-5.631,0),(5.233,0)]
