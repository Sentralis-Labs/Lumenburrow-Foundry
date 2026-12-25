"""Freshwalk. Renew a city sidewalk on a three metre pitch."""
title="Freshwalk   /   Street renewal"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["modern","urban"]
palette.extend("222c40 364655 55656b 829392 aab4ad d5d4bd b14c29 e57428 faba3f fbe690 287077 54a19c".split())


def sign(x,y,z):
    box(x,y,z,.426,.047,.416,24)
    for i in [-1,0,1]:
        rod((x+i*.116-.061,y-.036,z-.132),(x+i*.116+.061,y-.036,z+.132),.031,16)


def forms():
    for s in [-1,1]:
        box(0,1.067*s,.142,3,.095,.284,22)
        for i in range(5):
            box((i-2)*.671,1.139*s,.206,.064,.076,.412,17)
    for x in [-1.458,1.458]:
        box(x,0,.141,.084,2.039,.282,23)
    for i in range(5):
        box((i-2)*.543,0,.038,.532,2,.076,18)


def mesh():
    for i in range(10):
        rod((-1.392,(i-4.5)*.211,.022),(1.392,(i-4.5)*.211,.022),.022/cos(pi/8),17,8)
    for i in range(14):
        x=(i-6.5)*.207
        rod((x,-.99,.061),(x,.99,.061),.021,22,6)


def bay():
    box(0,0,.104,3,2,.208,19)
    for i in [-1,1]:
        box(.7525*i,0,.221,1.495,2,.038,20)
    box(0,-.903,.243,3,.018,.008,18)


def curb():
    for s in [-1,1]:
        loft([[(s*x,y,z) for x,z in [(.736,0),(1.5,0),(1.5,.24),(.736,h)]] for y,h in [(-1,.021),(.41,.24)]][::-s],20)
    loft([[(x,y,z) for y,z in [(-1,0),(.41,0),(.41,.24),(-1,.021)]] for x in [-.736,.736]],20)
    box(0,.705,.12,3,.59,.24,20)
    for i in range(11):
        x=(i-5)*.113
        for j in range(4):
            pot(x,-.931+j*.103,.027+.016*j,[(0,.036),(.021,.028)],24,6)


def floatboard():
    box(0,0,.038,1.329,.296,.076,18)
    for s in [-1,1]:
        rod((s*.489,0,.067),(0,0,.244),.032,17)
    rod((0,0,.096),(0,.974,1.61),.039,23,8)
    rod((0,.796,1.348),(0,1.016,1.673),.059,16,8)


def saw():
    for s in [-1,1]:
        for y in [-.27,.381]:
            rod((.216*s,y,.156),(.321*s,y,.156),.156/cos(pi/12),16,12)
        rod((.248*s,.271,.236),(.248*s,.876,1.159),.026,17,6)
    box(0,.043,.306,.487,.917,.143,18)
    box(0,.081,.559,.456,.473,.419,23)
    for i in range(5):
        box(0,-.168,.437+.059*i,.364,.041,.027,16)
    rod((-.31,.862,1.127),(.31,.862,1.127),.048,16,8)
    rod((.37,-.367,.338),(.42,-.367,.338),.327,19,16)
    rod((.197,-.367,.338),(.461,-.367,.338),.084,17,8)
    for i in range(9):
        a,b=i*pi/9,(i+1)*pi/9
        rod((.394,-.367+.35*cos(a),.338+.35*sin(a)),(.394,-.367+.35*cos(b),.338+.35*sin(b)),.063,24,5)


items={
    forms:("Casting frame","side forms",None,(-3,0,0,0)),
    mesh:("Steel grid","reinforcement",None,(-3,0,.086,0)),
    bay:("Cured bay","walkway slab",(3,.24,2),(3,0,0,0)),
    curb:("Dropped curb","tactile slope",None,(0,0,0,0)),
    floatboard:("Bull float","concrete tool",None,(-2.861,-2.716,0,0)),
    saw:("Slab saw","road cutter",(.753,.743,1.316),(2.581,-2.356,0,0)),
}
proxies={"curb":[proxy(s*1.118,.12,0,.764,.24,2) for s in [-1,1]]+[proxy(0,.12,-.705,1.472,.24,.59)]+[proxy(0,.5*(.021+.0365*i),1-.235*(i-.5),1.472,.021+.0365*i,.235) for i in range(1,7)]}
route_height=1.161
route=[(0,2.712),(0,-1.284)]
