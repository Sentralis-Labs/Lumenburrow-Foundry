"""Maple Tasting Fair. Pavilion, tasting counters and serving props."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("3e2530 5d3130 864537 b86738 c17b49 e3a65d ffdb8b fcf0c7 7f2336 b5302a e45724 f69326 ffc944 29413b 526746 95a544".split())
theme=["autumn","woodland","farm"]
title="Maple Tasting Fair"
category="structure"
categories={"cakes":"furniture","rack":"furniture","urn":"furniture","flight":"furniture","molds":"furniture"}


def pavilion():
    for s in (-1,1):
        for t in (-1,1):
            x,y=s*1.52,t*.922
            box(x,y,1.164,.121,.118,2.328,17)
            box(x,y,.146,.242,.216,.292,18)
            rod((x,y,1.773),(s*.967,y,2.234),.066,19)
        box(0,s*.924,2.257,3.347,.151,.171,18)
        loft([[(x,y,z) for x,z in [(0,3.157),(1.827*s,2.243),(1.827*s,2.376),(0,3.29)]] for y in (1.253*s,-1.253*s)],24)
        box(1.527*s,0,2.28,.122,2.311,.127,17)
    for j in range(9):
        x=(j-4)*.376
        loft([[(u,y,z) for u,z in [(x-.154,2.259),(x,1.988),(x+.154,2.259)]] for y in (-.987,-1.054)],27 if j%2 else 25)
    box(0,0,3.289,.19,2.619,.141,17)
    for s in (-1,1):
        box(1.111*s,.028,.407,.079,.603,.814,17)
        box(1.145*s,.468,.514,.111,.951,.096,18)
    box(0,.931,.514,3.124,.106,.101,18)
    box(0,.028,.831,2.735,.656,.098,20)


def cakes():
    for s in (-1,1):
        for t in (-1,1):
            box(.604*s,.31*t,.376,.091,.092,.752,18)
    box(0,0,.764,1.431,.802,.09,19)
    for s in (-1,1):
        x=.318*s
        pot(x,0,.806,[(0,.206),(.043,.294)],23,10)
        for j in range(4):
            pot(x+.009*(j%2),0,.846+j*.046,[(0,.219),(.048,.217)],20+j%2,9)
        pot(x,0,1.026,[(0,.187),(.023,.169)],18,9)
        box(x,0,1.061,.102,.084,.029,22)


def molds():
    for x in (-.435,.435):
        box(x,0,.043,.089,.517,.086,17)
        box(x,.05,.626,.069,.089,1.252,18)
    box(0,0,.813,1.042,.083,.928,19)
    for i in (-1,0,1):
        x=i*.326
        for z in (.607,1.02):
            box(x,-.044,z,.301,.033,.378,17)
            for s in (-1,1):
                rod((x,-.067,z-.031),(x+.104*s,-.067,z+.046),.058,20,4)
            box(x,-.079,z,.048,.034,.283,21)


def flight():
    box(0,0,.033,.727,.272,.066,17)
    for j in range(4):
        x=(j-1.5)*.174
        pot(x,0,.061,[(0,.052),(.117,.072),(.138,.074)],22,8)
        pot(x,0,.194,[(0,.062),(.009,.062)],20-j,8)
        box(x,-.127,.042,.096,.028,.037,23)


def urn():
    pot(0,0,0,[(0,.223),(.076,.237),(.145,.166),(.346,.152),(.408,.279),(.791,.282),(.87,.216)],18,10)
    pot(0,0,.849,[(0,.248),(.077,.135)],20,10)
    pot(0,0,.914,[(0,.039),(.064,.053)],17,8)
    rod((0,-.239,.46),(0,-.426,.46),.038,21,8)
    rod((0,-.395,.489),(0,-.395,.372),.029,17,6)
    box(0,-.337,.497,.123,.037,.043,25)
    for s in (-1,1):
        rod((.221*s,0,.753),(.419*s,0,.753),.031,17,6)


def rack():
    box(0,0,.077,1.48,.617,.154,17)
    for s in (-1,1):
        box(.682*s,0,.748,.089,.481,1.389,18)
    for j in range(3):
        z=.191+.432*j
        box(0,0,z,1.437,.481,.081,19)
        for i in range(3):
            x=(i-1)*.369
            box(x,0,z+.154,.197,.17,.232,18+i%3)
            box(x,0,z+.309,.071,.079,.087,17)
            box(x,-.086,z+.169,.144,.018,.116,22)


items={
    pavilion:("Tasting pavilion","red roof",None,(-2.311,2.011,0,0)),
    cakes:("Pancake table","syrup stacks",(1.431,1.077,.802),(1.581,1.891,0,0)),
    molds:("Leaf molds","maple sugar",(1.042,1.277,.517),(3.316,1.684,0,0)),
    flight:("Tasting flight","four grades",None,(-2.736,2.039,.88,0)),
    urn:("Pouring urn","brass spout",None,(-1.692,2.039,.88,0)),
    rack:("Bottle rack","three shelves",(1.48,1.443,.617),(1.641,-1.871,0,0)),
}
proxies={"pavilion":[proxy(1.52*s,1.16,.922*t,.148,2.32,.149) for s in (-1,1) for t in (-1,1)]+[proxy(0,.44,-.028,2.735,.88,.656),proxy(0,2.682,0,3.654,.942,2.506)]}
route=[(-5.011,0),(4.451,0)]
