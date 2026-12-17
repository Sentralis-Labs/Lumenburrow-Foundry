"""Skygirder. Straddle beam infrastructure."""
title="Skygirder   /   Metro loop"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("15263b 21425f 446184 8096ac adbfc8 dee5df fef4df 007e8d 33bbc2 87e3d4 eb5237 a93739 f6b340 595666".split())
category="structure"
theme=["urban","modern"]


def straight():
    box(0,0,.527,6,.82,1.054,19)
    box(0,0,1.127,6,.868,.146,21)
    for s in [-1,1]:
        box(0,s*.411,.596,6,.038,.147,17)
        for i in range(6):box(i-2.5,s*.417,.196,.616,.036,.056,20)


def curve():
    for j in range(12):
        for low,high,r,c in [(0,1.054,.41,19),(1.054,1.2,.434,21),(.523,.67,.43,17)]:
            loft([[(rad*sin(a),18-rad*cos(a),z) for a,rad in [(j*pi/144,18+r),((j+1)*pi/144,18+r),((j+1)*pi/144,18-r),(j*pi/144,18-r)]]
                  for z in [low,high]],c)


def pier():
    box(0,0,.138,1.849,2.553,.276,18)
    loft([[(u*w,v*d,z) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for z,w,d in [(.276,.726,.872),(.754,.551,.58),(3.687,.551,.58),(4.602,.71,1.287)]],20)
    box(0,0,4.721,1.61,2.711,.238,19)
    box(0,0,4.92,1.214,.827,.16,16)
    for s in [-1,1]:box(0,.581*s,2.412,.427,.024,2.524,23)


def offset():
    box(0,-2.771,.143,1.933,1.836,.286,18)
    box(0,-2.771,2.383,1.21,1.061,4.766,20)
    rod((0,-2.763,2.431),(0,.021,4.482),.529,19)
    box(0,-1.324,4.634,1.412,4.07,.412,20)
    box(0,0,4.92,1.214,.827,.16,16)
    box(0,-3.297,2.497,.534,.041,3.759,23)


def path():
    box(0,0,.138,6,1.206,.276,18)
    for j in range(18):box((j-8.5)/3,0,.294,.301,1.18,.036,20)
    for x in [-2.911,-1.497,0,1.497,2.911]:
        box(x,-.569,.815,.059,.059,1.192,17)
    for z in [.759,1.386]:
        rod((-3,-.569,z),(3,-.569,z),.043,28,8)
    for x in [-2.512,2.512]:
        box(x,.961,.117,.183,1.922,.234,19)


def stop():
    box(0,0,.096,1.694,.949,.192,17)
    for s in [-1,1]:
        rod((-.694,s*.361,.166),(.436,s*.361,1.166),.105,26,6)
        box(.523,s*.361,.696,.164,.167,1.278,26)
    box(.472,0,1.233,.222,1.762,.519,26)
    for i in [-1,0,1]:box(.351,i*.53,1.233,.054,.19,.511,22)
    rod((.509,0,1.407),(.509,0,1.951),.042,16,8)
    pot(.509,0,1.936,[(0,.156),(.249,.156)],26,10)


items={
    straight:("Guideway","six metre beam",(6,1.2,.838),[(x,0,5,0) for x in [-3,3]]),
    curve:("Sweep beam","fifteen degrees",None,(6,0,5,0)),
    pier:("Hammerhead pier","central support",(1.117,4.783,1.186),[(-5.236,0,0,0),(5.231,0,0,0),(6+18*sin(pi/15),18-18*cos(pi/15),0,12)]),
    offset:("Offset pier","cantilever",None,(0,0,0,0)),
    path:("Evacuation walk","guard rail",None,(-3,-2.314,5.014,0)),
    stop:("Buffer stop","warning beacon",(1.547,1.394,.902),(-5.151,0,6.2,180)),
}
proxies={
    "offset":[proxy(0,2.206,2.771,1.204,4.412,1.064),proxy(0,4.638,1.324,1.412,.412,4.07)],
    "path":[proxy(0,.156,0,6,.312,1.206),proxy(0,.853,.569,6,1.082,.059)],
    "curve":[proxy(18*sin(a),.6,-18*(1-cos(a)),.777,1.2,.893) for a in [(j+.5)*pi/72 for j in range(6)]],
}
route=[(-8,-2.475),(12,-2.475)]
