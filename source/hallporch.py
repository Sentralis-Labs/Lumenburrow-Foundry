"""Gothic Civic Portals and Public Stair Porches. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("171820 292935 373849 4b495b 666374 908891 c7b8ae eaddbf 402534 622435 952c46 c64157 75422a ab7438 e4b55f ffdd89".split())
theme = ["gothic","council","hall"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Gothic Civic Portals and Public Stair Porches"


def floor():
    box(0,0,.4,3,2.975,.8,17)
    box(0,0,.089,3,3,.162,18)
    box(0,0,.88,3,3,.16,19)
    for s in sides:
        box(0,s*1.449,.952,3,.04,.03,30)


def square():
    floor()
    for s in sides:
        box(s*1.353,-1.193,1.086,.211,.514,.252,18)


def center():
    floor()
    for s in sides:
        box(s*1.278,-1.131,1.111,.232,.572,.302,17)
        pot(s*1.278,-1.131,1.229,[(0,.137),(.484,.071),(.627,.101)],29,6)


def returnbay():
    floor()
    for s in sides:
        for i in range(3):
            box(s*(1.373-.213*i),-1.39,1.049,.183,.141,.178,20 if i%2 else 25)


def jamb():
    for s in sides:
        box(s*1.182,0,1.41,.533,.493,2.82,18)
        for i in range(6):
            box(s*1.182,-.253,.202+i*.413,.562,.097,.347,19+i%2)
        rod((s*.936,-.287,2.319),(0,-.287,2.841),.101,30,6)
    box(0,0,2.847,3,.491,.306,17)


def gate():
    jamb()
    for s in sides:
        box(s*.454,0,1.377,.908,.168,2.671,25)
        box(s*.454,-.091,1.203,.731,.047,2.126,24)
        for z in (.353,1.992):
            box(s*.577,-.142,z,.741,.063,.119,29)


def arch():
    jamb()
    for s in sides:
        rod((s*1.27,-.341,2.341),(0,-.341,2.922),.053,21,6)
    rod((0,-.397,2.812),(0,-.167,2.812),.156,26,6)


def wicket():
    jamb()
    box(0,0,1.368,1.931,.164,2.671,17)
    for x in (-.597,0,.597):
        box(x,-.091,1.181,.493,.049,1.924,26)
        for i in range(3):
            box(x,-.159,.381+i*.726,.501,.092,.081,18)


def marker():
    pot(0,0,0,[(0,.181),(.156,.201),(.279,.114),(.924,.122),(1.02,.15)],17,8)
    pot(0,0,.992,[(0,.194),(.254,.166),(.583,.037)],26,6)
    pot(0,0,1.172,[(0,.191),(.071,.183)],30,8)


def stairs():
    for i in range(6):
        y=(i-2.5)*.32
        box(0,y,.08*(i+1),2.234,.32,.16*(i+1),19+i%2)
        box(0,y-.16,.16*(i+1)-.047,1.996,.006,.038,30)
    for s in sides:
        for i in (0,2,5):
            box(s*1.018,(i-2.5)*.32,.16*i+.49,.076,.088,.857,18)
        rod((1.018*s,-.858,.887),(1.018*s,.858,1.745),.081,29,6)

items = {
    square: ("Recessed entry slab","porch",(3,.96,3),(-3,0,0,0)),
    center: ("Ceremonial landing","entry step",(3,.96,3),(0,0,0,0)),
    returnbay: ("Garnet return slab","porch end",(3,.96,3),(3,0,0,0)),
    gate: ("Closed council doors","doors",(3,3,.554),(-3,1.14,.96,0)),
    arch: ("Open brass portal","gate",None,(0,1.14,.96,0)),
    wicket: ("Civic shutter bay","shutter",(3,3,.55),(3,1.14,.96,0)),
    marker: ("Red stone finial","marker",(.397,1.576,.396),[(x,-1.013,.96,0) for x in (-3,3)]),
    stairs: ("Processional stair","steps",None,(0,-2.46,0,0)),
}
proxies = {"arch":[proxy(s*1.182,1.38,0,.555,2.76,.551) for s in sides]+[proxy(0,2.66,0,2.987,.68,.501)],
           "stairs":[proxy(0,.08*(i+1),(.8-i*.32),2.234,.16*(i+1),.32) for i in range(6)]}
route = [(-4.128,0),(4.128,0)]
route_height = 1.870
proxies["center"] = [proxy(0,.48,0,3,.96,3)]+[proxy(s*1.278,1.39,1.131,.28,.86,.56) for s in sides]
