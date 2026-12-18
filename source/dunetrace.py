"""Dunetrace. Footprints on the salt road."""
title="Dunetrace   /   Salt road"
from source.mesh import box,rod,pot,palette,loft
from math import pi,sin,cos
palette.extend("241c34 47273f 824246 bc5741 d8804d e6ad69 ffdaa0 fff1c4 194e59 288484 78dbc6 f3af3d".split())
theme=["fantasy","desert"]
category="structure"


def ridge():
    for i in range(5):
        y=(i-2)*.506
        h=.36+i*.162
        loft([[(x*w,y+d*v+h*.181*t,h*t) for x,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for w,d,t in [(1.918,.493,0),(1.514,.331,.741),(1.108,.081,1)]],21+i%2)


def sink():
    pot(0,0,0,[(0,1.367),(.098,1.297),(.145,.816)],20)
    pot(0,0,.145,[(0,.798),(.009,.698)],17)
    for j in range(12):
        a=j*pi/6
        pot(.981*cos(a),.981*sin(a),.056,[(0,.328),(.156,.292),(.253+.076*(j%3),.144)],21+j%2,6)


def track():
    box(0,0,.099,2.4,3,.198,21)
    for i in range(7):
        x=.197*sin(i*pi/3)
        y=(i-3)*.409
        box(x,y,.204,.682,.405,.012,20)
        for s in [-1,1]:
            pot(x+s*.587,y,.198,[(0,.286),(.083,.193),(.114,.081)],22,6)


def stones():
    box(0,0,.091,2.4,3,.182,21)
    for i in range(5):
        for j in (-1,0,1):
            box(j*.8,(i-2)*.6,.194,.78,.584,.044,18+(i+j)%2)
    for s in [-1,1]:
        for i in range(3):
            pot(.984*s,(i-1)*.923,.21,[(0,.214),(.043,.177)],21,7)


def refuge():
    for x,y,r,h in [(-.631,0,.628,1.642),(.417,.209,.846,2.541),(.897,-.468,.533,.776),(-.424,-.571,.518,.524)]:
        for i in range(4):
            z=h*.25*i
            w=r*(1-i*.068)
            pot(x,y,z,[(0,w),(.231*h,w*1.048),(.25*h,w*.904)],18+i%3,7)


def shaker():
    pot(0,0,0,[(0,.371),(.214,.313),(.328,.171)],18,7)
    pot(0,0,.254,[(0,.079),(1.948,.063)],17,8)
    box(0,0,1.953,1.407,.135,.132,18)
    for i in (-2,-1,1,2):
        x=i*.277
        h=1.386 if abs(i)==2 else 1.115
        rod((x,0,h),(x,0,1.934),.017,22)
        pot(x,0,h-.222,[(0,.058),(.139,.127),(.247,.076)],24,8)
        pot(x,0,h-.096,[(0,.131),(.043,.128)],27,8)
    pot(0,0,2.079,[(0,.178),(.286,.024)],27,6)


items={
    ridge:("Ripple dune","wind sand",(3.169,.616,2.462),(-3.843,1.544,0,0)),
    sink:("Burrow sink","false hollow",(2.148,.177,2.07),(-3.879,-1.598,0,0)),
    track:("Worm trace","raised spoor",(2.4,.216,3),(0,1.5,0,0)),
    stones:("Buried road","red flagstones",(2.4,.216,3),(0,-1.5,0,0)),
    refuge:("Red refuge","stone strata",(2.016,1.537,1.209),(3.443,1.413,0,0)),
    shaker:("Rattle post","brass warning",(.26,2.222,.26),(3.337,-1.223,0,0)),
}
route=[(0,2.548),(0,-2.548)]
route_height=1.133
