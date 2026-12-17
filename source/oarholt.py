"""Oarholt. River boathouse fittings."""
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,tau
category="structure"
theme=["rural","river"]
title="Oarholt   /   Boathouse"
palette.extend("302936 594040 804b33 af6946 ce8d58 ecc176 ffe4a5 254457 32687d 408f91 a9d1b5 c14b34".split())
sides=(-1,1)


def cradle():
    for s in sides:
        box(0,s*.32,.113,2.443,.151,.226,17)
        box(.974*s,0,.199,.21,1.695,.317,18)
        for t in sides:
            rod((s*.974,0,.256),(s*.974,t*.952,1.027),.139,19)
            rod((s*.974,t*.668,.843),(s*.974,t*.952,1.078),.153,23)
            box(s*.974,t*.667,.464,.122,.13,.643,17)


def oars():
    for s in sides:
        box(s*.721,0,.893,.144,.23,1.786,17)
        box(s*.721,0,.109,.21,.791,.218,18)
    for z in (.266,1.286):
        box(0,0,z,1.581,.357,.127,19)
    for j in range(4):
        x=(j-1.5)*.333
        rod((x,-.186,.323),(x,-.186,1.651),.047,21,8)
        rod((x-.087,-.186,.323),(x+.087,-.186,.323),.051,17,6)
        loft([[(x+s*w,-.186+t*.051,z) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for z,w in [(1.532,.039),(1.774,.139),(2.287,.115)]],23+j%3)
        box(x,-.186,2.067,.256,.126,.119,22)


def ropes():
    for s in sides:
        box(s*.8,0,.796,.124,.168,1.592,23)
        box(s*.8,0,.101,.177,.707,.202,24)
    rod((-1,0,1.491),(1,0,1.491),.092,18,8)
    for j in range(5):
        x=(j-2)*.286
        def loop(a):
            return (x,.178*sin(a),1.573-(.573-.042*(j%3))*(1-cos(a)))
        for k in range(12):
            rod(loop(k*tau/12),loop((k+1)*tau/12),.049,21-j%2,5)
        box(x,-.192,1.046,.144,.111,.104,27)


def pontoon():
    for s in sides:
        rod((-1.19,s*.519,.296),(1.19,s*.519,.296),.296/cos(tau/24),24,12)
        for t in sides:
            rod((s*.904,t*.519,.311),(s*.974,t*.519,.311),.296/cos(tau/24),23,12)
    for j in range(11):
        box((j-5)*.22,0,.636,.211,1.847,.121,19+j%2)
    for s in sides:
        for t in sides:
            box(s*.971,t*.691,.772,.113,.124,.191,16)
            box(s*.971,t*.691,.871,.274,.109,.079,16)


def winch():
    box(0,0,.108,1.092,.919,.216,17)
    for s in sides:
        box(s*.394,0,.519,.118,.336,.774,23)
        rod((s*.234,0,.647),(s*.313,0,.647),.364,24,12)
    rod((-.561,0,.647),(.637,0,.647),.106,16,8)
    for j in range(6):
        rod((j*.079-.237,0,.647),(j*.079-.156,0,.647),.216,20+j%2,12)
    rod((.602,0,.647),(.602,-.331,.892),.071,16)
    rod((.562,-.331,.892),(.869,-.331,.892),.067,19,8)
    rod((0,-.178,.729),(0,-.589,.398),.043,21,6)


def cabinet():
    box(0,0,.943,1.357,.813,1.886,23)
    box(0,0,1.914,1.512,.946,.109,21)
    for s in sides:
        box(s*.321,-.431,.952,.604,.079,1.762,24)
        box(s*.106,-.493,.953,.06,.107,.298,20)
        for z in (.311,1.571):
            box(s*.528,-.496,z,.271,.066,.097,16)
    for j in range(16):
        def p(a):
            return (.371*cos(a),-.539,.979+.371*sin(a))
        rod(p(j*tau/16),p((j+1)*tau/16),.094,22 if j%4==0 else 27,8)


items={
    cradle:("Skiff cradle","timber support",(2.217,.942,1.699),(-2.273,1.636,0,0)),
    oars:("Oar rack","paddle storage",(1.56,2.196,.477),(1.63,1.479,0,-8)),
    ropes:("Drying rail","coiled ropes",(1.724,1.546,.352),(1.539,-1.892,0,0)),
    pontoon:("Pontoon","floating deck",(2.403,.696,1.842),(-2.308,-1.264,0,0)),
    winch:("Boat winch","hand crank",(1.143,.942,.875),(2.86,-.458,0,-21)),
    cabinet:("Gear locker","ring storage",(1.381,1.948,.938),(3.43,1.613,0,-13)),
}
route=[(0,2.687),(0,-2.761)]
