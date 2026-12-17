"""Vinespan. Rope crossings between rain forest cliffs."""
title="Vinespan   /   Rain forest crossing"
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("382735 59322e 773f2c a6562d c47a43 e4a74c ffd37d 244b3a 398251 8ab738 c74329 1e7874".split())
theme=["rainforest","fantasy"]
category="structure"


def span():
    for j in range(20):
        x=-2.85+.3*j
        box(x,.033*sin(j*3),.157,.3,1.794,.114,18+j%3)
    for s in [-1,1]:
        y=s*.746
        box(0,y,.065,6,.139,.13,17)
        def rope(j):
            x=.5*j
            return x,y,1.176+.032*x*x
        for j in range(-6,6):
            rod(rope(j),rope(j+1),.049,21,6)
            rod((j*.5,y,.14),rope(j),.026,22)
            if j%2==0:
                rod((j*.5,y,.32),rope(j+1),.019,21)
                rod(((j+1)*.5,y,.32),rope(j),.019,21)
        rod((3,y,.14),rope(6),.026,22)


def gate():
    for s in [-1,1]:
        y=.882*s
        pot(0,y,0,[(0,.218),(.497,.19),(.523,.153),(2.794,.116),(2.967,.041)],18,8)
        for h in [.566,1.308,1.423,2.291,2.397]:
            pot(0,y,h,[(0,.176),(.091,.174)],21,8)
        rod((0,y,1.947),(0,.492*s,2.498),.077,17)
    box(0,0,2.538,.206,2.699,.186,17)
    for i in range(7):
        y=(i-3)*.24
        loft([[ (x,v,z) for v,z in [(y-.11,2.661),(y,2.35-.041*(i%3)),(y+.11,2.661)] ] for x in [-.119,.119]],26 if i%2 else 27)


def incline():
    for j in range(9):
        x=-1.35+j*.3
        loft([[(u,y,.214+(u+1.35)*.4+t) for u,t in [(x,-.128),(x,0),(x+.3,0),(x+.3,-.128)]] for y in [-.896,.896]],19+j%2)
    for s in [-1,1]:
        y=.733*s
        loft([[(x,v,z) for v,z in [(y-.063,h),(y+.063,h),(y+.063,h+.112),(y-.063,h+.112)]] for x,h in [(-1.35,0),(1.35,1.08)]],17)
        for j in range(4):
            x=-1.292+.86*j
            z=.14+.4*(x+1.35)
            rod((x,y,z),(x,y,z+1.181),.068,18,6)
        rod((-1.297,y,1.285),(1.296,y,2.322),.049,21,6)


def ladder():
    for s in [-1,1]:
        pot(.371*s,0,0,[(0,.034),(3.182,.039)],21,6)
    for j in range(10):
        z=.167+.311*j
        rod((-.483,0,z),(.483,0,z),.058,19,6)
        for s in [-1,1]:
            pot(s*.371,0,z-.078,[(0,.069),(.156,.068)],22,6)

def lookout():
    for i in range(10):
        x=.3*(i-4.5)
        box(x,0,.156,.3,3.107,.116,18+i%3)
    for y in [-1.311,0,1.311]:
        box(0,y,.064,3,.148,.128,17)
    for x in [-1.396,-.117,1.384]:
        pot(x,1.427,.16,[(0,.091),(1.29,.077)],18,7)
    for h in [.689,1.287]:
        box(0,1.427,h,2.876,.114,.108,19)
    for s in [-1,1]:
        box(s*1.36,-1.226,.676,.095,.588,.11,20)
        for y in [-1.444,-.989]:
            box(s*1.36,y,.521,.097,.11,.746,17)


def anchor():
    pot(0,0,0,[(0,.433),(.139,.442),(.296,.289),(.321,.186)],17,8)
    pot(0,0,.283,[(0,.159),(.929,.153),(1.165,.223),(1.211,.172)],19,8)
    for i in range(5):
        pot(0,0,.532+i*.119,[(0,.218),(.109,.217)],21+i%2,10)
    rod((-.441,0,1.153),(.432,0,1.153),.073,17,6)
    for i in range(5):
        a=i*1.25664
        rod((0,0,1.48),(.372*cos(a),.372*sin(a),1.673),.114,23+i%3)
        rod((.338*cos(a),.338*sin(a),1.674),(.612*cos(a),.612*sin(a),1.417),.081,24+i%2)


items={
    span:("Crossing deck","plank rope",None,(0,0,3.18,0)),
    gate:("Lashing gate","banner portal",None,[(x,0,3.18,0) for x in [-3,3]]),
    incline:("Uphill landing","ramp railing",None,(4.35,0,3.18,0)),
    ladder:("Drop ladder","rung rope",None,(-4.491,-1.536,.188,0)),
    lookout:("Fork platform","split lookout",None,(-4.5,0,3.18,0)),
    anchor:("Leaf bollard","vine mooring",(.517,1.361,.517),(-5.439,.763,3.394,0)),
}
proxies={
    "span":[proxy(0,.107,0,6,.214,1.737)]+[proxy(0,.718,s*.741,5.6,1,.077) for s in [-1,1]],
    "gate":[proxy(0,1.477,s*.882,.316,2.954,.321) for s in [-1,1]],
    "lookout":[proxy(0,.107,0,3,.214,3.107)],
    "incline":[proxy(-1.2+.3*i,.095+.12*i,0,.3,.238,1.792) for i in range(9)]
}
route=[(-5.166,0),(3.001,0)]
route_height=4.304
