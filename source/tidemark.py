"""Tidemark. Masonry modules along the canal."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Tidemark   /   Canal stairs"
palette.extend("242638 373d50 505667 6a7377 939796 c6bca9 e5d6ad 7c5747 b16a46 b78950 3d7676 6db6ad".split())


def landing():
    for i in range(4):
        box((i-1.5)*.6,0,.186,.6,2.4,.372,17+i%2)
        for j in range(4):
            box((i-1.5)*.6,(j-1.5)*.6,.496,.6,.6,.248,19+(i+j)%2)
    for s in [-1,1]:
        box(s*1.433,0,.31,.466,2.4,.62,18)
        box(s*1.433,-.905,.663,.227,.176,.086,22)


def fan():
    for i in range(4):
        for j in range(7):
            a,b=(j-3.5)*.174,(j-2.5)*.174
            h=.155*(4-i)
            loft([[(r*sin(t),(-.795 if i==0 and r<1.1 else -r*cos(t)),z) for r,t in [(1.057+.399*i,a),(1.456+.399*i,a),(1.456+.399*i,b),(1.057+.399*i,b)]] for z in [0,h]],19+(i+j)%2)
    box(0,-.3975,.31,1.508,.795,.62,20)


def arch():
    for s in [-1,1]:
        for j in range(6):
            box(1.366*s,0,.159+j*.318,.528,.799,.318,18+j%2)
        box(1.366*s,0,1.906,.619,.911,.171,21)
    for i in range(13):
        a,b=i*pi/13,(i+1)*pi/13
        w=.487 if i==6 else .404
        loft([[(r*cos(t),y,1.934+r*sin(t)) for r,t in [(1.09,a),(1.618,a),(1.618,b),(1.09,b)]] for y in [w,-w]],19+i%3)
    box(0,-.51,3.259,.249,.048,.264,26)


def bank():
    for i in range(5):
        for j in range(4):
            box((j-1.5)*.6,.072*i,.124+i*.248,.6,.981-.144*i,.248,17+(i+j)%3)
    box(0,.263,1.301,2.4,.554,.122,21)
    for x in (-.872,.872):
        box(x,-.067,.687,.304,.924,1.374,18)


def gauge():
    box(0,0,1.032,.482,.456,2.064,18)
    box(0,-.246,1.011,.287,.057,1.914,22)
    for j in range(19):
        box(-.047,-.281,.099+j*.1,.171 if j%5==0 else .081,.031,.026,16)
    box(0,-.289,.62,.349,.062,.06,26)
    box(0,-.289,1.62,.349,.062,.06,24)
    pot(0,0,2.048,[(0,.39),(.102,.381),(.277,.08)],21,8)


def drain():
    box(0,.129,.521,1.487,.772,1.042,18)
    for i in range(12):
        a,b=i*pi/6,(i+1)*pi/6
        loft([[(r*cos(t),y,.51+r*sin(t)) for r,t in [(.336,a),(.491,a),(.491,b),(.336,b)]] for y in [-.191,-.489]],20+i%2)
    rod((0,-.281,.51),(0,-.227,.51),.349,16,12)
    for i in range(-2,3):
        x=i*.126
        h=(.361**2-x*x)**.5
        rod((x,-.417,.51-h),(x,-.417,.51+h),.031,25,6)


items={
    landing:("Stone landing","pier tile",(3.332,.62,2.4),[(0,0,0,0),(0,2.4,0,0)]),
    fan:("Fan stair","canal descent",None,(0,-1.2,0,0)),
    arch:("Flood arch","water gate",None,(0,1.224,.62,0)),
    bank:("Stepped bank","retaining wall",(2.4,1.315,.781),(-3.368,1.684,0,0)),
    gauge:("High water gauge","depth marker",(.483,2.133,.488),(-2.24,-.221,0,0)),
    drain:("Grated outlet","canal drain",(1.463,1.008,.827),(2.886,.165,0,0)),
}
proxies={
    "arch":[proxy(s*1.366,1.121,0,.528,2.242,.799) for s in [-1,1]]+[proxy(0,3.136,0,2.631,.699,.805)],
    "fan":[proxy(0,.31,.3975,1.508,.62,.795)]+[proxy(0,.0775*(4-i),(1.1255 if i==0 else 1.057+.399*(i+.5)),1.213 if i==0 else 1.467,.155*(4-i),.661 if i==0 else .399) for i in range(4)]
}
route_height=1.54
route=[(0,1.771),(0,-3.325)]
