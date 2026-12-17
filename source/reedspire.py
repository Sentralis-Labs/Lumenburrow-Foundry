"""Reedspire. Eight sided lakeside pavilion."""
title="Reedspire   /   Pagoda"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("31263b 663039 992f34 d94a31 fe9136 ffdf8e fff4cf 284451 327079 5db8a5 4e7e47 94b947".split())
category="structure"


def octagon(z,r):
    return [(r*cos(i*pi/4+pi/8),r*sin(i*pi/4+pi/8),z) for i in range(8)]


def base():
    loft([octagon(z,r) for z,r in [(0,2.947),(.169,2.95),(.236,2.812),(.622,2.789),(.696,2.948),(.764,2.948)]],6)
    loft([octagon(.756,2.906),octagon(.813,2.906)],20)
    for x,y,z in octagon(.432,2.793):
        pot(x,y,.161,[(0,.127),(.497,.128)],7,8)


def frame():
    for i,(x,y,z) in enumerate(octagon(0,2.453)):
        pot(x,y,0,[(0,.21),(.194,.207),(.281,.158)],7,8)
        pot(x,y,.274,[(0,.146),(2.617,.147)],18,10)
        for h in [.311,2.574]:
            pot(x,y,h,[(0,.161),(.082,.17)],21,8)
        box(x,y,2.829,.446,.46,.204,17)
        a,b,_=octagon(0,2.453)[(i+1)%8]
        rod((x,y,2.808),(a,b,2.808),.146,19)
    loft([octagon(2.919,2.686),octagon(3.018,2.686)],17)


def eaves():
    loft([octagon(z,r) for z,r in [(0,2.846),(.154,3.554),(.243,3.524),(.328,2.414),(.678,1.641),(1.216,.603),(1.36,.354)]],23)
    for x,y,z in octagon(0,1):
        for r,h,t,b in [(3.79,.417,3.45,.248),(3.45,.248,2.409,.342),(2.409,.342,1.614,.703),(1.614,.703,.341,1.371)]:
            rod((x*r,y*r,h),(x*t,y*t,b),.079,24,6)
        pot(3.79*x,3.79*y,.361,[(0,.072),(.156,.098),(.243,.023)],21,7)
    for j in range(8):
        x,y,z=octagon(.124,3.471)[j]
        a,b,z=octagon(.124,3.471)[(j+1)%8]
        rod((x,y,z),(a,b,z),.067,20)


def finial():
    pot(0,0,0,[(0,.411),(.129,.379),(.229,.137),(.901,.076),(1.256,.018)],21,10)
    for j in range(5):
        r=.349-j*.047
        pot(0,0,.249+j*.149,[(0,r),(.058,r),(.132,.119)],20,10)

def rail():
    for x in [-.662,0,.662]:
        box(x,0,.436,.103,.102,.872,18)
        pot(x,0,.872,[(0,.088),(.063,.089),(.121,.034)],21,7)
    for z in [.174,.739]:
        box(0,0,z,1.738,.126,.121,19)
    for i in range(2):
        x=(i-.5)*.662
        for s in [-1,1]:
            rod((x-.311*s,0,.214),(x+.311*s,0,.691),.041,18)


def steps():
    for i in range(5):
        h=.1626*(i+1)
        box(0,(i-2)*.337,h/2,1.621,.337,h,7)
        for s in [-1,1]:
            box(.817*s,(i-2)*.337,h*.5+.041,.139,.337,h+.082,6)


items={
    base:("Island podium","octagon platform",None,(0,0,0,0)),
    frame:("Vermilion posts","pillar ring",None,(0,0,.813,0)),
    eaves:("Swept tier","pagoda roof",None,(0,0,3.831,0)),
    finial:("Tiered spire","roof crown",None,(0,0,5.191,0)),
    steps:("Entry flight","stone stair",None,(0,-3.562,0,0)),
    rail:("Cross lattice","lacquer rail",(1.731,.872,.113),[(2.266*cos(i*pi/4),2.266*sin(i*pi/4),.813,i*45+90) for i in range(8) if i!=6]),
}
proxies={"frame":[proxy(x,1.416,-y,.28,2.832,.28) for x,y,z in octagon(0,2.453)],
         "steps":[proxy(0,.0813*(i+1),(2-i)*.337,1.622,.1626*(i+1),.337) for i in range(5)],
         "base":[proxy(0,.4065,0,5.381,.813,2.191)]+[proxy(0,.4065,s*(1.298+.405*i),4.94-.81*i,.813,.405) for s in [-1,1] for i in range(4)]}
route_height=1.735
route=[(0,3.861),(0,-1.502)]
