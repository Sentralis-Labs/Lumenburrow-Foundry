"""Beamcroft. Townhouse half loft."""
title="Beamcroft   /   Open attic"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
palette.extend("472c35 75413a 97533c bf7951 e0a667 f1cd91 944333 c36442 2f525c 438181 7a93a1 9ababa".split())


def truss():
    for s in [-1,1]:
        x=2.674*s
        box(x,0,.456,.237,.253,.912,17)
        rod((x,0,.73),(0,0,3.982),.178,17)
        rod((x,0,.278),(s*1.738,0,1.807),.103,18)
        rod((s*.714,0,3.121),(0,0,3.621),.079,19)
        for z in [.348,.773]:
            box(x,0,z,.257,.269,.091,24)
    box(0,0,2.878,2.044,.213,.184,18)
    rod((0,-.171,3.878),(0,.171,3.878),.155,17,8)
    box(0,0,3.476,.18,.191,1.112,17)
    rod((0,-.164,2.861),(0,.155,2.861),.074,20,8)


def run():
    for j in range(4):
        x=-2.604+j*.741
        z=.173+j*.901
        box(x,0,z,.174,3.2,.346,17)
    for j in range(9):
        x=-2.781+j*.309
        h=.099+j*.376
        loft([[(a,y,b) for a,b in [(x,h),(x+.309,h+.376),(x+.206,h+.476),(x-.103,h+.1)]] for y in [-1.6,1.6]][::-1],22+j%2)


def dormer():
    for s in [-1,1]:
        box(.872*s,0,.947,.141,.477,1.894,17)
        loft([[(x,y,z) for y,z in [(-.161,0),(.712,0),(.076,1.911),(-.161,1.911)]] for x in [.916*s,.993*s]][::s],18)
        rod((1.062*s,0,1.748),(0,0,2.614),.111,22)
    box(0,0,1.071,1.701,.174,1.604,24)
    for i in range(5):
        box((i-2)*.387,-.134,1.049,.057,.127,1.664,19)
    for z in [.543,1.03,1.51]:
        box(0,-.112,z,1.616,.135,.048,19)
    loft([[(x,y,z) for x,z in [(-.983,1.831),(.983,1.831),(0,2.547)]] for y in [-.042,.39]][::-1],20)
    box(0,0,.163,2.117,.767,.326,17)


def frame():
    for s in [-1,1]:
        box(s*.633,0,.074,.117,1.716,.148,16)
        box(0,.803*s,.069,1.191,.116,.138,17)
        box(.566*s,0,.106,.047,1.454,.047,20)
    for j in range(4):
        y=(j-1.5)*.344
        box(0,y,.069,1.154,.116,.091,19)


def chimney():
    box(0,0,1.641,.694,.66,3.282,21)
    for i in range(11):
        for j in range(2):
            box((j-.5)*.349,-.336,.147+i*.294,.338,.057,.282,22+(i+j)%2)
    box(0,0,3.254,.874,.821,.18,17)
    for s in [-1,1]:
        pot(.188*s,0,3.314,[(0,.176),(.511,.143),(.552,.178),(.629,.171),(.63,.129),(.318,.091)],23,8)


def floor():
    for i in range(16):
        y=(i-7.5)*.2
        if abs(y)<.796:
            box(-.914,y,.109,3.772,.197,.218,18+i%2)
            box(2.536,y,.109,.528,.197,.218,18+i%2)
        else:
            box(0,y,.109,5.6,.197,.218,18+i%2)
    for s in [-1,1]:
        box(0,s*1.544,.067,5.6,.112,.134,16)


items={
    floor:("Loft bay","timber floor",None,(0,0,0,0)),
    frame:("Access frame","ladder hatch",None,(1.622,0,.137,0)),
    truss:("King post","roof frame",None,[(0,-1.462,.218,0),(0,1.462,.218,0)]),
    run:("Purlin slope","roof half",None,(0,0,.759,0)),
    dormer:("Deep dormer","latticed window",(1.971,2.263,.449),(0,1.306,.218,0)),
    chimney:("Twin flues","brick chimney",(.714,3.786,.682),(-1.824,.773,.218,0)),
}
proxies={"truss":[proxy(2.616*s,.903,0,.361,1.806,.251) for s in [-1,1]]+[proxy(0,3.198,0,2.648,1.061,.218)],
         "floor":[proxy(-.914,.109,0,3.772,.218,3.2),proxy(2.536,.109,0,.528,.218,3.2)]+[proxy(1.622,.109,s*1.2,1.3,.218,.8) for s in [-1,1]]}
route_height=1.163
route=[(0,2.615),(0,-.644)]
