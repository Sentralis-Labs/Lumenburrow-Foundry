"""Driftice. Glacial formations for a frozen crossing."""
from math import cos, sin, tau
from source.mesh import box, pot, loft, rod, palette
from source.collision import box as proxy

palette.extend("304371 35628b 3887a7 65b5c7 99dcd6 c8eff1 f5fbec 9498ca".split())
title="Driftice   /   Glacial rift"
category="structure"
theme=["frozen","cave"]
sides=(-1,1)


def strata():
    for j in range(6):
        x=(j%3)*.079
        z=.426*j
        loft([[(x+r*a,r*b,z+t) for a,b in
               [(-1.14,-.31),(-.53,-.59),(.46,-.522),(1.143,-.24),(.921,.555),(-.884,.467)]]
              for t,r in [(0,1.012),(.308,1.08),(.441,.966)]],[16,17,19,18,20,21][j])
    for i in sides:
        pot(i*.716,-.309,2.436,[(0,.237),(.213,.164),(.451,.033)],21,6)


def melt():
    pot(0,0,0,[(0,1.04),(.178,1.14)],17,10)
    pot(0,0,.17,[(0,1.116),(.029,1.123)],18,10)
    for j in range(9):
        a=tau*j/9
        b=tau*(j+1)/9-.035
        loft([[(r*cos(t),r*sin(t),z) for r,t in [(.739,a),(1.182,a),(1.182,b),(.739,b)]]
              for z in (.174,.313+.062*(j%3))],20+j%2)
    for x,y,r in [(-.382,.034,.24),(.226,.228,.188),(.29,-.252,.104)]:
        pot(x,y,.188,[(0,r),(.051,r*.91)],21,5)


def curtain():
    for i in sides:
        pot(i*1.281,0,0,[(0,.373),(1.141,.42),(2.498,.289)],18,6)
        pot(i*1.281,0,0,[(0,.511),(.397,.357)],20,7)
    box(0,0,2.678,3.182,.766,.478,19)
    box(0,0,2.922,3.292,.837,.166,21)
    for j in range(15):
        x=(j-7)*.201
        h=.297+.117*(j%2)+.445*(abs(x)>1.04)
        pot(x,-.313,2.558-h,[(0,.008),(h*.747,.087),(h,.137)],20+j%3,5)


def span():
    for j in range(9):
        y=(j-4)*.348
        w=.963+.056*(j%2)
        loft([[(x*r,t,z) for x,t in [(-w,y-.174),(w,y-.174),(w,y+.174),(-w,y+.174)]]
              for z,r in [(.229,.838),(.486,1),(.541,.998)]],19+j%2)
        for i in sides:
            pot(i*.826,y,.454,[(0,.184),(.199,.136),(.297+.113*(j%3),.036)],21,5)
    for i in sides:
        box(0,i*1.343,.168,1.661,.434,.336,17)


def dome():
    for j in range(12):
        a=tau*j/12
        b=tau*(j+1)/12
        if j in (8,9):
            b-=.103
        loft([[(r*cos(t),r*sin(t),z) for r,t in [(u-.147,a),(u,a),(u,b),(u-.147,b)]]
              for u,z in [(1.123,0),(.984,.803),(.63,1.22),(.216,1.393)]],18+j%3)
    pot(0,0,1.298,[(0,.411),(.161,.151)],21,10)


def ridge():
    for j in range(7):
        x=(j-3)*.356
        y=.136*(-1)**j
        h=.686+.239*(j%3)
        loft([[(x+a*r-t*.234,y+b*r,t*h) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for t,r in [(0,.263),(.682,.192),(1,.036)]],18+j%4)
        pot(x,-.239,0,[(0,.304),(.249,.227),(.343,.117)],21,5)


items={
    curtain:("Icicle curtain","cave portal",None,(0,1.911,0,0)),
    span:("Glacier crossing","ice bridge",None,(0,-.609,0,0)),
    strata:("Blue strata","ice cliff",(2.342,2.586,.964),(-2.916,.811,0,46)),
    melt:("Melt pool","water floes",(1.991,.345,2.052),(2.496,-1.088,0,-13)),
    dome:("Cracked dome","ice shell",(1.932,1.224,1.911),(2.896,1.349,0,-16)),
    ridge:("Pressure ridge","frozen shards",(2.564,.837,.647),(-2.717,-1.413,0,28)),
}
proxies={
    "curtain":[proxy(i*1.281,1.226,0,.842,2.452,.827) for i in sides]+[proxy(0,2.557,0,3.071,.896,.746)],
    "span":[proxy(0,.393,0,1.891,.296,3.132)]+
           [proxy(i*.823,.729,0,.251,.376,3.132) for i in sides],
}
route_height=1.456
route=[(0,1.841),(0,-.612)]
