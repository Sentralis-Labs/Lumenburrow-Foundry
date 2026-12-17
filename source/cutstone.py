"""Cutstone. A limestone yard with an assembled tripod hoist."""
from math import cos, sin, tau
from source.mesh import box, loft, rod, pot, palette
from source.collision import box as proxy

palette.extend("c0b3a1 a79b91 d6c9ae 807d80 b48b52".split())
title = "Cutstone   /   Quarry works"
category = "workshop"


def block(x,y,z,w,d,h,c):
    loft([[(x+i*a,y+j*b,z+t) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for a,b,t in [(w/2,d/2,0),(w/2,d/2,h-.028),(w/2-.027,d/2-.027,h)]],c)


def cutting():
    for i in (-1,1):
        for j in (-1,1):
            box(.664*i,.306*j,.403,.121,.121,.806,1)
        box(.664*i,0,.235,.118,.697,.083,2)
    box(0,0,.799,1.6,.78,.123,2)
    block(-.146,0,.8605,1.143,.511,.276,18)
    for i in (-1,0,1):
        box(.073,.151*i,1.16,.026,.087,.13,6)
    rod((.523,-.29,.895),(.62,.229,.895),.043,3,6)
    box(.604,.14,.944,.32,.147,.167,5)
    for i in (-1,1):
        box(.604+.126*i,.14,.944,.028,.159,.178,7)


def stock():
    for j in range(3):
        z=.413*j
        for i in (-1,1):
            box(.46*i,0,z+.041,.127,.98,.082,2)
        for i in (-1,1):
            block(i*.386,0,z+.082,.76,.876,.331,(16,17,18)[(j+i)%3])
    for i in (-1,1):
        box(i*.29,0,1.246,.055,.916,.019,20)
        for j in (-1,1):
            box(i*.29,j*.451,.67,.055,.016,1.169,20)


feet = [(-1,-.58),(1,-.58),(0,1.09)]


def tripod():
    for x,y in feet:
        box(x,y,.124,.306,.306,.248,6)
        rod((x,y,.175),(.043*x,.043*y,2.973),.114,2,6)
        for p in (.074,.77,.82):
            a=(x*(1-p),y*(1-p),.175+2.8*p)
            rod(a,(a[0]-.026*x,a[1]-.026*y,a[2]+.073),.139,1 if p>.1 else 5,6)
    pot(0,0,2.78,[(0,.246),(.216,.22)],5,8)
    pot(0,0,2.992,[(0,.163),(.067,.15)],20,8)


def pulley():
    for s in (-1,1):
        box(0,.14*s,.409,.29,.057,.577,1)
        box(0,.14*s,.67,.31,.066,.063,6)
        box(0,.14*s,.167,.31,.066,.063,6)
    rod((0,-.11,.42),(0,.11,.42),.23,20,12)
    rod((0,-.207,.42),(0,.207,.42),.063,5,8)
    box(0,0,.752,.14,.146,.256,6)
    box(0,0,.685,.157,.32,.084,5)
    rod((-.184,0,.348),(0,0,.044),.033,4,6)
    rod((.184,0,.348),(0,0,.044),.033,4,6)
    box(0,0,.055,.091,.09,.11,5)


def sling():
    block(0,0,0,1.04,.588,.459,16)
    for s in (-1,1):
        box(.352*s,0,.047,.09,.738,.075,5)
        for j in (-1,1):
            x,y=.352*s,.336*j
            box(x,y,.259,.082,.067,.455,6)
            rod((x,y,.459),(0,0,1.103),.032,5)
            for k in range(1,5):
                a=k/5
                rod((x*(1-a),y*(1-a),.459+a*.644),(x*(.94-a),y*(.94-a),.497+a*.644),.049,6)
    box(0,0,1.117,.142,.13,.169,20)


def rail():
    for j in range(5):
        y=(j-2)*.48
        box(0,y,.062,1.34,.166,.124,1)
        for s in (-1,1):
            box(.453*s,y,.138,.23,.153,.028,5)
            box(.534*s,y,.163,.037,.047,.034,7)
    for s in (-1,1):
        box(.453*s,0,.181,.064,2.4,.092,6)
        box(.453*s,0,.249,.114,2.4,.044,7)


items = {
    cutting: ("Splitting bench","mallet wedge masonry",(1.56,.93,.77),(-1.62,-1.01,0,-7)),
    stock: ("Ashlar stock","stone pallet straps",(1.54,1.24,.90),(-1.62,1.12,0,0)),
    tripod: ("Lifting tripod","timber hoist",None,(1.82,1.01,0,0)),
    pulley: ("Pulley assembly","sheave axle",None,(1.82,1.01,1.91,0)),
    sling: ("Chain sling","suspended stone",(.99,.46,.58),(1.82,1.01,.723,0)),
    rail: ("Cart track","iron rails sleepers",None,(1.82,-1.08,0,0)),
}
proxies = {
    "tripod":[proxy(x*f,h,-y*f,.4,.68,.4) for x,y in feet for h,f in ((.34,.937),(1.02,.715),(1.7,.48))],
    "rail":[proxy(s*.453,.135,0,.115,.27,2.4) for s in (-1,1)],
}
route = [(0,2),(0,-2)]
