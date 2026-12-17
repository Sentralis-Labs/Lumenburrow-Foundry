"""Packridge. Mountain receiving shelter for caravans."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import tau,sin,cos
category="structure"
theme=["mountain","rural"]
title="Packridge   /   Caravan halt"
palette.extend("2d293b 4d3642 693e32 95583b b57a44 da9d5e edc87b 575461 837c81 a09d96 316364 53968c a64637 c96849".split())
sides=(-1,1)


def feed():
    for s in sides:
        for t in sides:
            rod((.723*s,.346*t,.036),(.723*s,-.247*t,.699),.069,18)
            box(.723*s,.346*t,.052,.193,.173,.104,17)
        rod((-.947,.303*s,.801),(.947,.303*s,.801),.061,20,6)
        box(.93*s,0,.674,.089,.653,.428,19)
    for j in range(3):
        for t in sides:
            box(0,(.061+.098*j)*t,.507+.109*j,1.846,.101,.116,20)
    box(0,0,.711,1.779,.447,.119,21)
    for j in range(9):
        rod((j*.188-.732,-.165,.758),(j*.188-.649,.137,.834),.041,22,5)


def saddle():
    for s in sides:
        for t in sides:
            box(.424*s,.242*t,.043,.137,.149,.086,18)
            rod((.424*s,.242*t,.053),(.424*s,0,1.06),.048,20,6)
    rod((-.607,0,1.021),(.607,0,1.021),.09,18,8)
    for s in sides:
        box(0,.211*s,.892,.762,.104,.509,26)
        box(0,.219*s,.684,.769,.116,.048,22)
        box(.36*s,0,1.19,.142,.527,.223,18)
        box(0,.284*s,.84,.139,.078,.534,19)
        box(0,.297*s,.566,.287,.093,.072,23)
    box(0,0,1.098,.682,.476,.139,19)


def tether():
    pot(0,0,0,[(0,.405),(.127,.409),(.305,.22),(.991,.181)],24,7)
    pot(0,0,.944,[(0,.273),(.116,.26),(.227,.129)],25,7)
    rod((0,-.099,.793),(0,-.264,.793),.069,17,8)
    def rim(t):
        return (.146*cos(t),-.247,.676+.146*sin(t))
    for j in range(12):
        rod(rim(j*tau/12),rim((j+1)*tau/12),.031,23,6)


def awning():
    for s in sides:
        x=1.476*s
        pot(x,.66,0,[(0,.128),(2.558,.096)],18,8)
        box(x,.66,.211,.433,.497,.422,24)
        rod((x,.711,2.493),(x,-.941,2.078),.081,20,6)
        rod((x,.659,1.65),(x,-.51,2.207),.073,19,6)
    for i in range(8):
        x=(i-3.5)*.439
        loft([[(u,y,z) for y,z in [(-1.003,2.133),(.964,2.628),(.964,2.713),(-1.003,2.218)]]
              for u in (x-.2195,x+.2195)],26 if i%2 else 27)
        box(x,-.981,2.096,.437,.043,.114,28)
    box(0,.636,2.489,3.269,.157,.112,18)


def net():
    box(0,0,.059,1.245,.952,.118,18)
    for s in sides:
        box(.288*s,0,.406,.544,.856,.576,21 if s<0 else 20)
        box(0,.186*s,.861,1.024,.336,.323,28)
    for j in range(5):
        x=(j-2)*.224
        for s in sides:
            rod((x,.467*s,.104),(x,.376*s,1.042),.022,22,5)
        rod((x,-.379,1.042),(x,.378,1.042),.022,22,5)
    for j in range(4):
        y=(j-1.5)*.230
        for s in sides:
            rod((s*.588,y,.102),(s*.538,y,1.047),.023,17,5)
        rod((-.542,y,1.047),(.542,y,1.047),.023,17,5)
    for j in range(3):
        for s in sides:
            box(0,(.453-.027*j)*s,.283+.241*j,1.151,.045,.045,22)


def hitch():
    for s in sides:
        pot(.867*s,0,0,[(0,.131),(.943,.112)],18,7)
        pot(.867*s,0,.821,[(0,.144),(.11,.141)],23,7)
    rod((-1.113,0,.748),(1.113,0,.748),.098,19,8)
    for j in range(3):
        x=(j-1)*.502
        rod((x-.079,0,.748),(x+.079,0,.748),.12,22,8)
        rod((x,-.088,.762),(x,-.143,.427),.027,21,5)


items={
    feed:("Raised manger","hay trough",(1.904,.821,.643),(2.637,1.744,0,-9)),
    saddle:("Saddle rest","saddle blanket",(1.043,1.199,.523),(-2.417,.441,0,5)),
    tether:("Stone tether","iron ring",(.507,1.036,.481),(1.756,-1.214,0,0)),
    awning:("Caravan awning","trail canopy",None,(0,0,0,0)),
    net:("Cargo net","tied baggage",(1.179,1.053,.883),(2.966,-.659,0,-6)),
    hitch:("Hitching rail","rope ties",(2.103,.881,.223),(-2.439,-1.297,0,0)),
}
proxies={"awning":[proxy(s*1.476,1.307,-.66,.31,2.614,.371) for s in sides]+
                   [proxy(0,2.357,.02,3.506,.596,1.955)]}
route=[(0,2.036),(0,-2.536)]
