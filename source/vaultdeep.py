"""Vaultdeep. Cold-cut masonry meets a mineral cavern."""
from math import cos, sin, pi
from source.mesh import pot, rod, loft, box, palette
from source.collision import box as proxy

palette.extend("25283e 414361 5b617c 878ba2 43778a 8cdac1 99ecf2".split())
title = "Vaultdeep   /   Sunken passage"
category = "structure"
sides = (-1,1)


def arch():
    for i in sides:
        for j in range(5):
            box(i*1.13,0,.19+j*.38,.45,.54,.374,17+j%2)
        box(i*1.13,0,.12,.60,.65,.24,18)
        box(i*1.13,0,1.83,.60,.64,.16,19)
    for j in range(11):
        a,b = pi*j/11,pi*(j+1)/11
        d,r = (.378,1.50) if j==5 else (.28,1.37)
        loft([[(rad*cos(t),y,1.90+rad*sin(t)) for rad,t in
               [(.90,a),(r,a),(r,b),(.90,b)]] for y in (d,-d)],19 if j==5 else 17+j%2)
    for i in sides:
        rod((0,-.391,3.27),(i*.098,-.391,3.10),.022,20)
        rod((i*.098,-.391,3.10),(0,-.391,2.94),.022,20)


def column():
    box(0,0,.12,.99,.99,.24,17)
    pot(0,0,.24,[(0,.51),(.14,.47),(.22,.38)],19,8)
    pot(0,0,.46,[(0,.36),(.65,.35)],18,10)
    pot(0,0,.52,[(0,.41),(.08,.41)],20,10)
    for j in range(10):
        a = j*pi/5
        h = .34+.13*cos(3*a)
        rod((.29*cos(a),.29*sin(a),.96),(.29*cos(a),.29*sin(a),1.1+h),.085,18,5)
    pot(0,0,1.09,[(0,.31),(.25,.28)],17,8)


def cavern():
    for i in sides:
        pot(i*1.42,0,0,[(0,.68),(.63,.59),(1.44,.48),(2.42,.75)],17,7)
        pot(i*1.71,-.38,0,[(0,.55),(.84,.43),(1.72,.17)],18,5)
        pot(i*1.03,-.22,2.11,[(0,.45),(.36,.74),(1.13,.46)],18,6)
    pot(0,0,2.54,[(0,1.01),(.42,1.34),(1.11,.53)],17,7)
    for i in range(4):
        pot((i-1.5)*.34,-.54,2.24+.15*(i%2),[(0,.01),(.59,.17)],20,6)


def shelf():
    pot(0,0,0,[(0,1.06),(.24,1.13),(.44,.94)],17,7)
    pot(-.12,.04,.43,[(0,.89),(.24,.98),(.29,.93)],18,7)
    for i in range(5):
        a=i*1.24
        pot(.90*cos(a),.90*sin(a),.25,[(0,.13),(.22,.21),(.31,.14)],20,5)


def spires():
    for x,y,h,r in [(0,.08,1.81,.31),(-.36,-.08,1.12,.22),(.38,-.05,.82,.19),(.08,-.31,.64,.15)]:
        pot(x,y,0,[(0,r),(.28*h,.86*r),(.74*h,.39*r),(.94*h,.21*r),(h,.012)],20,6)
        pot(x,y,.73*h,[(0,.405*r),(.21*h,.22*r),(.28*h,.01)],21,6)


def drain():
    box(0,0,.045,1.48,1.48,.09,16)
    for i in sides:
        box(i*.67,0,.135,.16,1.50,.125,18)
        box(0,i*.67,.135,1.18,.16,.125,19)
        for j in sides:
            pot(i*.67,j*.67,.195,[(0,.044),(.022,.04)],20,6)
    for i in range(-3,4):
        box(.164*i,0,.132,.073,1.22,.07,6)
    for j in sides:
        box(0,.33*j,.109,1.22,.081,.05,5)


items = {
    arch: ("Keystone arch","dungeon entry rune",None,(0,-.4,0,0)),
    column: ("Fractured pillar","ruin broken column",(.84,1.27,.84),(-2.52,-1.48,0,0)),
    cavern: ("Grotto mouth","cave stalactites",None,(0,3.44,0,0)),
    shelf: ("Basalt shelf","ledge stone platform",(1.55,.72,1.55),(3.12,1.38,0,0)),
    spires: ("Jade stalagmites","mineral crystal",(.93,1.2,.66),(2.43,-1.53,0,0)),
    drain: ("Sunken grate","sewer drainage iron",(1.5,.195,1.5),(-2.44,1.14,0,0)),
}
proxies = {
    "arch":[proxy(i*1.13,.96,0,.46,1.92,.54) for i in sides]+[proxy(0,2.86,0,2.65,.82,.54)],
    "cavern":[proxy(i*1.42,1.21,0,1.21,2.42,1.16) for i in sides]+[proxy(0,2.93,0,2.66,.95,1.31)],
}
route = [(0,2),(0,-4.44)]
