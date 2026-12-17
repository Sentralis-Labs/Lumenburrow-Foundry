"""Giltleaf. Abbey scriptorium fittings."""
from source.mesh import rod,box,pot,loft,palette
from math import sin,cos,tau
category="structure"
theme=["medieval","interior"]
title="Giltleaf   /   Scriptorium"
palette.extend("422b38 644032 905332 b5713c d99e52 ebc466 f2d18c ffe7ab 396079 164e53 a83936 c94a31".split())
sides=(-1,1)


def stretcher():
    for s in sides:
        box(.881*s,0,1.05,.118,.164,2.1,17)
        box(.881*s,0,.093,.181,.781,.186,18)
    for z in (.416,1.951):
        box(0,0,z,1.966,.14,.103,18)
    box(0,0,1.181,1.264,.056,1.183,22)
    for i in range(5):
        x=(i-2)*.251
        for s in sides:
            rod((x,0,1.181+.58*s),(x+.067,0,1.181+.771*s),.024,23)
            rod((.614*s,0,1.181+x),(.849*s,0,1.151+x),.024,23)


def bench():
    for s in sides:
        box(.779*s,0,.488,.153,.777,.976,17)
        box(.779*s,0,.113,.261,1.226,.226,18)
    box(0,0,.353,1.721,.111,.173,19)
    def slab(x,w,d,h,c):
        loft([[(u,y,1.037+y*.286+v) for y,v in [(-d,-h),(d,-h),(d,h),(-d,h)]]
              for u in (x-w/2,x+w/2)],c)
    slab(0,2.072,.548,.076,18)
    box(0,-.523,.977,2.081,.096,.146,20)
    for s in sides:
        for j in range(2):
            x=s*.466
            loft([[(u,y,1.133+.286*y+v+j*.031) for y,v in [(-.381,-.024),(.381,-.024),(.381,.012),(-.381,.012)]]
                  for u in (x-.323,x+.323)],22+j)
        for j in range(5):
            y=.224-.12*j
            rod((s*.276,y,1.182+.286*y),(s*.679,y,1.182+.286*y),.017,16)


def page():
    pot(0,0,0,[(0,.478),(.133,.484),(.213,.149),(.576,.121)],17,8)
    box(0,0,1.061,.939,.104,1.131,25)
    box(0,-.067,1.06,.828,.045,1.033,21)
    box(0,-.094,1.059,.751,.034,.946,23)
    box(-.187,-.119,1.319,.251,.036,.277,26)
    rod((-.187,-.152,1.319),(-.187,-.129,1.319),.091,21,6)
    for j in range(7):
        w=.297 if j<3 else .601
        box(.294-w/2,-.12,1.427-.121*j,w,.021,.026,24)


def grinder():
    box(0,0,.066,1.063,.731,.132,16)
    pot(-.113,0,.128,[(0,.246),(.126,.204),(.466,.379),(.472,.322),(.247,.176)],24,10)
    pot(-.113,0,.359,[(0,.187),(.091,.247)],26,10)
    rod((-.16,0,.378),(.318,0,.973),.083,19,8)
    pot(.321,0,.138,[(0,.119),(.137,.164),(.196,.141)],27,8)


def scrolls():
    for s in sides:
        box(s*.773,0,1.034,.117,.614,2.068,17)
    for j in range(5):
        z=.162+j*.449
        box(0,0,z,1.671,.711,.109,18)
        if j<4:
            for i in range(4):
                x=(i-1.5)*.339
                rod((x,-.419,z+.202),(x,.281,z+.202),.158,22+i%2,10)
                rod((x,-.444,z+.202),(x,-.411,z+.202),.091,18,8)


def case():
    box(0,0,.331,.842,.337,.662,25)
    for h in (.103,.567):
        box(0,0,h,.869,.367,.077,21)
    for j in range(4):
        x=(j-1.5)*.184
        h=1.187+.132*(j%2)
        rod((x,0,.594),(x*2,0,h),.023,20)
        for k in range(4):
            z=.908+k*.101
            u=x*(1+(z-.594)/(h-.594))
            rod((u,0,z),(u+.144,0,z+.157),.054,23 if j%2 else 24)
            rod((u,0,z),(u-.067,0,z+.111),.031,21)


items={
    stretcher:("Vellum frame","parchment cords",(1.893,2.061,.288),(-2.44,1.48,0,8)),
    bench:("Copying bench","paired leaves",(2.048,1.145,1.092),(-2.186,-.971,0,-7)),
    page:("Illuminated leaf","gilded stand",(.882,1.573,.541),(1.404,-1.643,0,-13)),
    grinder:("Pigment mortar","red mineral",(1.012,.718,.701),(2.873,-.894,0,-9)),
    scrolls:("Scroll pigeonholes","manuscripts",(1.639,2.016,.742),(2.711,1.446,0,0)),
    case:("Quill case","feathers",(.842,1.224,.361),(1.19,.757,0,5)),
}
route=[(0,2.728),(0,-2.567)]
