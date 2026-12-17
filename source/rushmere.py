"""Rushmere. Wetland harvest tools with woven reeds and waxed canvas."""
from source.mesh import box,pot,rod,loft,palette
from math import cos,sin,tau
category="structure"
theme=["rural","wetland"]
title="Rushmere   /   Marsh harvest"
palette.extend("302932 563832 835139 b46e42 dda65b f6cd7b 1d4948 397062 94ac56 516d3e a94935 d58044".split())
sides=(-1,1)


def punt():
    box(0,0,.059,2.859,.792,.118,17)
    for s in sides:
        box(0,.381*s,.245,2.914,.081,.297,23)
        box(0,.38*s,.405,2.961,.105,.069,20)
        box(1.415*s,0,.266,.091,.772,.352,18)
        box(.797*s,0,.368,.317,.791,.077,19)
    for j in range(6):
        box(0,.102*(j-2.5),.131,2.718,.094,.052,18)
    for j in range(3):
        x=-.3+j*.261
        pot(x,0,.153,[(0,.086),(.225,.128)],20,8)
        for t in sides:
            rod((x,0,.33),(x+.068*t,.114*t,.645),.058,24+j%2,5)


def screen():
    for s in sides:
        box(.804*s,0,.729,.092,.12,1.458,17)
        box(.804*s,0,.057,.198,.721,.114,18)
    for z in (.689,1.328):
        box(0,0,z,1.761,.116,.083,19)
        for j in range(6):
            x=(j-2.5)*.253
            rod((x,0,z+.04),(x,-.108,z-.194),.037,21,6)
            pot(x,-.115,z-.459,[(0,.108),(.123,.119),(.33,.031)],24 if j%3 else 25,6)
            pot(x,-.115,z-.207,[(0,.066),(.059,.062)],20,6)


def boots():
    for s in sides:
        x=.133*s
        box(x,-.069,.047,.239,.418,.094,16)
        box(x,-.083,.126,.228,.376,.117,22)
        pot(x,.016,.151,[(0,.109),(.158,.102),(.393,.119)],23,10)
        pot(x,.016,.502,[(0,.126),(.084,.128)],20,10)
        pot(x,.016,.584,[(0,.092),(.005,.092)],16,10)
        box(x,.113,.526,.068,.023,.209,17)


def trap():
    pot(0,0,0,[(0,.281),(.094,.365),(.529,.359),(.821,.158),(.974,.214)],19)
    for j in range(12):
        a=j*tau/12
        def point(r,z):
            return (cos(a)*r,sin(a)*r,z)
        rod(point(.36,.084),point(.357,.534),.021,21,5)
        rod(point(.357,.534),point(.157,.831),.021,21,5)
    for z,r in ((.069,.38),(.276,.384),(.508,.376),(.809,.193),(.963,.231)):
        pot(0,0,z,[(0,r),(.044,r)],18)
    pot(0,0,1.004,[(0,.167),(.007,.167)],16)


def poles():
    for s in sides:
        box(.617*s,0,.053,.331,.547,.106,17)
    for j in range(3):
        for k in range(3-j):
            z=.16+.091*j
            y=.111*(k-1+j*.5)
            rod((-1.176+.063*k,y,z),(1.152+.099*j,y,z),.057,19+j%2,8)
            rod((1.071+.099*j,y,z),(1.219+.099*j,y,z),.064,22,8)
    for s in sides:
        rod((s*.619,0,.217),(s*.709,0,.217),.194,26,10)


def crate():
    for j in range(4):
        y=(j-1.5)*.21
        rod((-.76,y,.104),(.761,y,.104),.104/cos(tau/16),19,8)
    box(0,0,.226,1.223,.679,.105,17)
    for j in range(3):
        for s in sides:
            box(0,.302*s,.326+.113*j,1.164,.067,.092,20)
            box(.557*s,0,.326+.113*j,.065,.568,.092,18)
    for s in sides:
        for t in sides:
            box(.492*s,.224*t,.438,.087,.087,.413,23)


items={
    punt:("Herb punt","marsh boat",(2.921,.413,.812),(-2.321,1.274,0,3)),
    screen:("Drying screen","hanging reeds",(1.722,1.442,.339),(2.161,1.077,0,0)),
    boots:("Marsh boots","waxed waders",(.483,.532,.347),(-1.108,-.171,0,-16)),
    trap:("Eel basket","woven trap",(.719,.972,.721),(1.346,-.598,0,0)),
    poles:("Punting poles","bound shafts",(2.418,.379,.392),(-2.281,-1.31,0,6)),
    crate:("Floating crate","timber floats",(1.524,.583,.833),(2.922,-1.304,0,9)),
}
route=[(0,2.23),(0,-2.111)]
