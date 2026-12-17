"""Galeperch. A ridge post for winged couriers."""
title="Galeperch   /   Feather crags"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("222335 353856 545977 8086a4 a6b6c6 d5dfdb fff3d9 6d3c39 a96941 d09956 ffd277 b83c45 296973 60334b 88cecd".split())
theme=["fantasy","mountain"]
category="structure"


def shelf():
    loft([[(w*cos(a*pi/4),d*sin(a*pi/4),z) for a in range(8)]
          for w,d,z in [(.746,.506,0),(.668,.486,.678),(1.291,1.161,1.289),(1.243,1.164,1.569)]],18)
    pot(0,0,1.569,[(0,1.001),(.077,1.033)],25,12)
    for i in range(12):
        a=i*pi/6
        rod((1.014*cos(a-.36),1.014*sin(a-.36),1.639),(1.013*cos(a+.36),1.013*sin(a+.36),1.792),.096,23+i%3,6)


def wind():
    for x in [-1.523,0,1.523]:
        box(x,0,.138,.346,.713,.276,18)
        box(x,0,1.247,.142,.163,2.331,23)
        rod((x,-.266,.165),(x,-.051,.831),.081,24)
        pot(x,0,2.396,[(0,.133),(.227,.027)],26,6)
    for i in [-1,1]:
        for j in range(7):
            box(i*.763,.028,.491+j*.227,1.476,.067,.188,28 if j!=5 else 26)
        for z in [.324,2.101]:
            box(i*.764,0,z,1.588,.144,.126,24)


def perch():
    pot(0,0,0,[(0,.627),(.227,.546),(.376,.299)],18,8)
    pot(0,0,.342,[(0,.213),(1.575,.139)],23,8)
    for s in [-1,1]:
        rod((0,0,1.354),(s*.557,0,1.903),.085,25,7)
    box(0,0,1.947,1.934,.461,.187,24)
    for x in [-.733,.733]:
        box(x,0,1.945,.13,.485,.207,26)
    box(0,0,2.069,1.276,.522,.057,28)


def basket():
    for x in [-.682,.682]:
        box(x,0,.076,.218,1.054,.152,17)
        box(x,0,.731,.152,.141,1.395,23)
        rod((x,0,1.318),(x*.6,0,.618),.057,25)
    box(0,0,1.413,1.598,.158,.116,24)
    box(0,0,.667,1.108,.689,.407,25)
    for z in [.498,.698,.863]:box(0,0,z,1.143,.728,.048,23)
    for i in [-1,0,1]:
        box(i*.337,0,.862,.303,.513,.264,27 if i==0 else 28)
        box(i*.337,0,.914,.073,.529,.184,26)


def landing():
    box(0,0,.318,5.2,4,.636,17)
    for i in range(4):
        for j in range(4):
            box((i-1.5)*1.3,j-1.5,.726,1.3,1,.18,18+(i+j)%2)
    for s in [-1,1]:
        for j in range(3):
            x=s*(1.557+j*.279)
            y=.722-j*.319
            box(x,y,.82,.178,1.613,.008,26)
        box(s*2.514,0,.82,.172,4,.008,21)


def stairs():
    for i in range(6):
        h=(i+1)*.136
        box(0,(i-2.5)*.354,h/2,2.426,.354,h,18+i%2)
        for x in [-1.086,1.086]:
            box(x,(i-2.5)*.354,h+.045,.254,.354,.09,25)


items={
    shelf:("Cliff nest","woven ledge",(1.402,1.569,1.009),(-4.463,1.226,0,0)),
    wind:("Wind screen","teal slats",(3.136,2.132,.159),(0,2.622,0,0)),
    perch:("Sentinel post","padded rail",(.569,2.068,.456),(4.226,1.153,0,0)),
    basket:("Mail cradle","three parcels",(1.417,1.306,.719),(3.377,-2.71,0,0)),
    landing:("Cliff landing","wing stripes",(5.2,.816,4),(0,0,0,0)),
    stairs:("Cut stair","six risers",None,(0,-3.062,0,0)),
}
proxies={"stairs":[proxy(0,.068*(i+1),(2.5-i)*.354,2.426,.136*(i+1),.354) for i in range(6)]}
route=[(0,4.644),(0,-1.569)]
route_height=1.739
