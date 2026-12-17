"""Needleway. Deck system for mature redwoods."""
title="Needleway   /   Canopy trail"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("3e2831 653731 995535 c38246 f2b966 fee194 263e46 257572 52ada1 a33e34".split())
category="structure"


def sector(a,b,z,c):
    corners=[(r*cos(t),r*sin(t)) for t,r in [(a,1.61),(a,3),(b,3),(b,1.61)]]
    loft([[(x,y,h) for x,y in corners] for h in [max(0,z-.0315),z+.15]],c)


def pole(a,z):
    x,y=2.91*cos(a),2.91*sin(a)
    rod((x,y,z),(x,y,z+1.117),.068,17,5)
    pot(x,y,z+1.082,[(0,.068),(.071,.084)],20,5)


def rail(a,b,z,h):
    rod((2.91*cos(a),2.91*sin(a),z+1.073),(2.91*cos(b),2.91*sin(b),h+1.073),.062,20,6)


def spiral():
    for j in range(20):
        a=(j-20)*pi/16-pi/2
        h=.1815*j
        sector(a,a+pi/16,h,18+j%2)
        if j%4==0:
            u=a+pi/32
            rod((1.164*cos(u),1.164*sin(u),h+.063),(1.837*cos(u),1.837*sin(u),h+.063),.069,17)
        pole(a,h)
        rail(a,a+pi/16,h,h+.1815)
    pole(-pi/2,.1815*20)


def deck():
    for i in range(-8,12):
        a=i*pi/16
        sector(a,a+pi/16,0,19+i%2)
        if i%4==0:
            u=a+pi/32
            rod((1.164*cos(u),1.164*sin(u),.063),(1.837*cos(u),1.837*sin(u),.063),.069,17)
        if i not in [-8,-1,0,11]:
            pole(a,0)
            rail(a,a+pi/16,0,0)
    pole(-pi/16,0)
    pole(11*pi/16,0)


def lift():
    box(0,0,.079,1.31,1.24,.158,18)
    for s in [-1,1]:
        for t in [-1,1]:
            box(.586*s,.559*t,1.13,.086,.085,2.26,22)
            rod((.586*s,.559*t,2.208),(0,0,2.931),.038,20)
        for j in range(4):
            box(s*.59,0,.29+j*.228,.066,1.174,.158,23)
    for j in range(4):
        box(0,.561,.29+j*.228,1.125,.064,.158,23)
    box(0,0,2.239,1.317,1.244,.102,17)
    pot(0,0,2.897,[(0,.111),(.139,.107),(.219,.044),(.733,.044)],22,8)


def ladder():
    for s in [-1,1]:
        rod((s*.359,0,.027),(s*.359,0,3.83),.043,20,6)
        for j in range(12):
            pot(s*.359,0,j*.296,[(0,.065),(.091,.063)],17,6)
    for j in range(12):
        box(0,0,.083+j*.296,.91,.147,.077,19)


def bridge():
    for j in range(16):
        box(.125+j*.25-2,0,.097,.247,1.198,.106,18+j%2)
    for s in [-1,1]:
        y=s*.551
        box(0,y,.037,4,.125,.074,17)
        for j in range(5):
            box(j-2,y,.602,.081,.089,1.113,17)
        for h in [.654,1.12]:
            rod((-2,y,h),(2,y,h),.041,20,6)


def nest():
    box(0,0,.075,3,2.971,.15,19)
    for s in [-1,1]:
        box(.359*s,-1.505,.073,.104,.196,.11,17)
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*1.396,t*1.393,1.247,.119,.128,2.494,17)
        for i in range(4):
            if s==1:
                box(0,1.394,.284+i*.213,2.829,.101,.181,18+i%2)
            else:
                for t in [-1,1]:
                    box(t*.952,-1.394,.284+i*.213,.897,.101,.181,18+i%2)
            box(1.396,0,.284+i*.213,.102,2.787,.181,18+i%2)
    box(0,0,2.498,3.216,3.216,.144,23)
    loft([[(s*r,t*r,h) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]] for r,h in [(1.711,2.547),(.152,3.693)]],24)
    pot(0,0,3.678,[(0,.134),(.402,.069)],20,8)


items={
    spiral:("Winding stair","radial steps",None,(0,0,0,0)),
    deck:("Split platform","ring deck",None,(0,0,3.63,0)),
    lift:("Cargo cage","sling rope",(1.22,2.25,1.15),(8.44,0,0,0)),
    ladder:("Rope ladder","hanging rungs",None,(8.617,-1.524,0,0)),
    bridge:("Canopy span","rail planks",None,(4.94,0,3.63,0)),
    nest:("Watch nest","lookout shelter",None,(8.44,0,3.63,0)),
}
proxies={"bridge":[proxy(0,.075,0,4,.15,1.198)]+[proxy(0,.618,s*.551,4,1.066,.089) for s in [-1,1]],
         "nest":[proxy(0,.075,0,3,.15,2.97)]+[proxy(0,.568,-1.394,2.818,.836,.107)]+[proxy(t*.952,.568,1.394,.897,.836,.107) for t in [-1,1]]+[proxy(1.396,.568,0,.101,.836,2.772)]}
route=[(2.3,0),(9.1,0)]
route_height=4.69
