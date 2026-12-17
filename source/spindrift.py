"""Spindrift. Salt-silvered steps through a wave-cut headland."""
from math import cos,sin,pi
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
category="structure"
theme=["coastal","nature"]
title="Spindrift   /   Headland path"
palette.extend("333545 495063 797889 a6988b d4c4ac f5eed6 493738 76534c ab8260 d8b989 607355 95a359 d04039".split())


def steps():
    for i in range(8):
        y=(i-3.5)*.344
        h=.166*(i+1)
        for s in (-1,1):
            box(s*.655,y,(h-.083)/2,.119,.344,h-.083,23)
            box(0,y+s*.085,h-.042,1.547,.167,.084,24+(i+int(s>0))%2)
            for t in (-1,1):
                pot(.654*t,y+s*.085,h-.008,[(0,.019),(.011,.019)],17,6)
    for i in (0,3,7):
        h=(i+1)*.166
        box(-.713,(i-3.5)*.344,.5*(h+1.029),.112,.12,h+1.029,22)
    rod((-.713,-1.309,1.103),(-.713,1.321,2.372),.082,25,6)


def landing():
    for s in (-1,1):
        for t in (-1,1):
            box(.663*s,.63*t,.609,.138,.136,1.218,23)
        box(0,.63*s,1.168,1.537,.142,.174,22)
        for t in (-1,1):
            rod((-.67*t,.63*s,.145),(.67*t,.63*s,1.159),.071,24)
    for j in range(8):
        box(0,(j-3.5)*.2,1.286,1.547,.2,.084,24+j%2)


def arch():
    for i in range(13):
        a,b=pi*i/13,pi*(i+1)/13
        r=2.207+.163*sin(3*i)
        R=2.207+.163*sin(3*i+3)
        loft([[(q*cos(t),y,.986+q*sin(t)) for q,t in [(1.36,a),(r,a),(R,b),(1.36,b)]] for y in [.592,-.544-.071*(i%3)]],17+i%3)
    for s in (-1,1):
        for j in range(3):
            pot(s*1.824,0,j*.321,[(0,.832-j*.046),(.335,.752-j*.05)],16+j,7)
        for i in range(3):
            pot(s*(2.18+.299*i),-.373,.0,[(0,.49),(.289,.357),(.356,.14)],18+i%2,6)


def bentgrass():
    for j in range(19):
        x=.363*sin(j*2.4);y=.311*cos(j*2.4)
        h=.256+.099*(j%4)
        loft([[(x+d+u*r,y+v*r,z) for u,v in [(-1,-1),(1,-1),(0,1)]]
              for d,r,z in [(0,.043,0),(.07,.034,.571*h),(.249,.004,h)]],26+j%2)


def rail():
    for s in (-1,1):
        x=.969*s
        box(x,0,.568,.133,.14,1.136,23)
        box(x,0,1.112,.145,.149,.106,21)
        for z in (.417,.946):
            for k in range(3):
                pot(x,0,z+k*.031,[(0,.12),(.029,.12)],25,8)
    for h in (.461,.991):
        for i in range(8):
            def knot(k):
                return (-.97+.2425*k,0,h-.151*sin(k*pi/8))
            rod(knot(i),knot(i+1),.032,24,6)


def lookout():
    pot(0,0,0,[(0,.249),(.124,.251),(.22,.1),(1.147,.082)],17,8)
    for s in (-1,1):
        box(s*.148,0,1.287,.047,.139,.343,28)
    for x in (-.067,.067):
        rod((x,-.329,1.419),(x,.253,1.419),.093,18,8)
        rod((x,-.411,1.419),(x,-.308,1.419),.072,16,8)
        rod((x,.247,1.419),(x,.308,1.419),.096,16,8)
    box(0,0,1.169,.321,.165,.097,28)


items={
    steps:("Headland stair","planks ascent",None,(-1.907,0,0,0)),
    landing:("Braced landing","viewing platform",(1.546,1.328,1.6),(-1.907,2.176,0,0)),
    lookout:("Coin binoculars","lookout scope",(.312,1.464,.329),(-1.907,2.682,1.328,0)),
    arch:("Surf arch","rock passage",None,(1.992,.68,0,0)),
    rail:("Rope barrier","salt bollards",(2.062,1.122,.135),(3.674,-1.486,0,0)),
    bentgrass:("Wind bent grass","dune vegetation",None,[(-.539,-.614,0,0),(3.179,-.435,0,0),(-.757,1.522,0,0)]),
}
categories={"bentgrass":"vegetation"}
proxies={
    "steps":[proxy(0,(j+1)*.083,(3.5-j)*.344,1.547,(j+1)*.166,.344) for j in range(8)],
    "arch":[proxy(s*1.879,1.074,0,1.299,2.148,1.215) for s in (-1,1)]+[proxy(0,2.716,0,3.497,.871,1.159)],
}
route=[(1.992,2.362),(1.992,-2.186)]
