"""Ironzig. Brick district switchback stairs, in 3 metre storeys."""
title="Ironzig   /   Apartment stairs"
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
palette.extend("182233 233146 3b495c 5f7482 96a9ad 317576 4f9994 a13225 cc482a ef8436 ffb83f f9d789".split())
category="structure"
theme=["urban","modern"]


def rail(a,b):
    x,y=a
    u,v=b
    for t in [0,.25,.5,.75,1]:
        box(x+(u-x)*t,y+(v-y)*t,.704,.048,.047,1.1,17)
    for h,c in [(.551,17),(1.221,24)]:
        rod((x,y,h),(u,v,h),.044,c,6)


def floor():
    box(0,0,.067,1.48,2.56,.134,17)
    for j in range(16):
        box(0,(j-7.5)*.16,.151,1.48,.128,.058,19)
    rail((-.685,-1.21),(-.685,.041))
    rail((-.683,-1.206),(.596,-1.206))
    box(-.719,.667,.127,.041,1.138,.102,26)
    for s in [-1,1]:
        box(.67,1.204*s,.696,.084,.081,1.099,17)
        box(.67,1.204*s,1.251,.118,.118,.063,26)


def turn():
    box(0,0,.074,1.48,2.56,.148,18)
    for j in range(10):
        box((j-4.5)*.148,0,.164,.127,2.56,.032,20)
    rail((.658,-1.201),(.658,1.201))
    for s in [-1,1]:
        rail((-.648,s*1.201),(.617,s*1.201))
    for j in range(4):
        box(.084,j*.247-.37,.181,.061,.148,.005,26)


def flight():
    for j in range(8):
        x=-1.12+.32*j
        z=.18+.1875*(j+1)
        box(x,0,z-.041,.32,1.159,.082,18)
        box(x-.144,0,z-.019,.032,1.167,.038,26)
        for y in [-.36,0,.36]:
            box(x,y,z-.004,.128,.297,.012,17)
    for s in [-1,1]:
        y=s*.556
        box(-1.178,y,.084,.153,.114,.168,18)
        rod((-1.24,y,.099),(1.24,y,1.537),.107,17)
        for j in range(5):
            x=-1.188+j*.593
            top=1.22+(x+1.421)*1.5/2.844
            base=.169+.375*j
            box(x,y,(top+base)/2,.047,.048,top-base,17)
        for z,c in [(.638,17),(1.247,24)]:
            rod((-1.421,y,z-.027),(1.423,y,z+1.473),.046,c,6)


def brace():
    box(0,.658,.747,1.42,.092,1.494,18)
    for s in [-1,1]:
        x=.584*s
        box(x,.581,.739,.156,.084,1.478,16)
        box(x,0,1.417,.111,1.287,.121,18)
        rod((x,.531,.102),(x,-.524,1.423),.076,21)
        for j in range(4):
            rod((x,.483,.179+.367*j),(x,.553,.179+.367*j),.053,19,6)
    box(0,-.532,1.341,1.303,.079,.083,18)

def pier():
    for s in [-1,1]:
        y=1.129*s
        box(0,y,.741,.124,.154,1.482,17)
        box(0,y,.059,.329,.333,.118,19)
        for x in [-.126,.126]:
            pot(x,y,.111,[(0,.029),(.043,.028)],26,6)
        rod((.052*s,y,.138),(.052*s,-y,1.379),.056,21)
    box(0,0,1.436,.198,2.518,.128,18)


def barrier():
    for s in [-1,1]:
        box(.625*s,0,.139,.126,.357,.278,17)
        box(.625*s,0,.638,.074,.082,1.276,18)
    box(0,0,.796,1.248,.061,.213,24)
    for i in range(6):
        rod((i*.198-.529,-.039,.719),(i*.198-.431,-.039,.875),.042,27)
    for z in [.387,1.122]:
        box(0,0,z,1.243,.064,.055,17)


items={
    floor:("Access landing","building platform",None,[(-2.02,0,h,0) for h in [0,3]]),
    turn:("Return deck","half landing",None,(2.02,0,1.5,0)),
    flight:("Steel flight","open risers",None,[(0,-.64,0,0),(0,.64,1.5,180)]),
    brace:("Wall brackets","triangular hanger",None,(-2.02,.624,1.506,0)),
    pier:("X trestle","load post",None,(2.168,0,0,0)),
    barrier:("Maintenance bar","swing closure",(1.307,1.19,.135),(-1.961,-.21,3.18,0)),
}
proxies={
    "flight":[proxy(-1.12+.32*i,.139+.1875*(i+1),0,.32,.082,1.16) for i in range(8)],
    "turn":[proxy(0,.09,0,1.48,.18,2.56),proxy(.654,.692,0,.061,1,2.41)]+[proxy(0,.692,s*1.204,1.361,1,.064) for s in [-1,1]],
    "floor":[proxy(0,.09,0,1.48,.18,2.56),proxy(-.685,.692,.584,.056,1,1.153),proxy(0,.692,1.206,1.297,1,.051)],
    "pier":[proxy(0,.743,0,.161,1.486,2.429)],
}
route=[(1.976,.789),(1.976,-.791)]
route_height=2.595
