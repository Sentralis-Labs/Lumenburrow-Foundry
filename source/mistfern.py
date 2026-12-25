"""Mistfern. Porcelain and sea glass."""
title="Mistfern   /   Home bathroom"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["modern","urban"]
palette.extend("23243a 404259 67788a 97aeb3 c3dada f1e9d7 854b3e ba5440 e4ab60 295659 3d8a86 87bdae".split())


def tap(x,y,z):
    rod((x,y,z),(x,y,z+.224),.027,18,8)
    rod((x,y,z+.213),(x,y-.172,z+.213),.032,19,8)
    rod((x,y-.152,z+.212),(x,y-.152,z+.146),.026,18,8)


def bowl(x,y,z,w,d):
    for i in range(16):
        a,b=i*pi/8,(i+1)*pi/8
        loft([[(x+r*w*cos(t),y+r*d*sin(t),z+h) for r,h in [(.716,0),(.578,.063),(.823,.227),(1,.227)]] for t in [a,b]],21)
    pot(x,y,z+.045,[(0,.11),(.024,.103)],19,8)
    loft([[(x+r*w*cos(i*pi/8),y+r*d*sin(i*pi/8),z+h) for i in range(16)] for r,h in [(.713,0),(.629,.062)]],20)




def shower():
    box(0,0,.032,1.429,1.311,.064,20)
    pot(0,.301,.064,[(0,.071),(.006,.071)],17,10)
    for s in [-1,1]:
        x=.672*s
        box(x,0,1.114,.048,1.266,2.136,27)
        for y in [-.606,.606]:
            box(x,y,1.121,.083,.079,2.17,18)
        box(x,0,2.174,.07,1.327,.054,19)
        box(x*.298,.501,1.091,.049,.161,.113,19)
    box(0,.612,1.113,1.345,.081,2.151,25)
    box(0,.453,1.087,.513,.079,.069,18)
    rod((0,.489,1.089),(0,.489,2.228),.031,18,8)
    rod((0,.489,2.224),(0,-.084,2.224),.032,18,8)
    pot(0,-.081,2.114,[(0,.204),(.039,.21),(.108,.058)],19)


def vanity():
    box(0,.236,.497,1.299,.096,.994,25)
    box(0,0,.551,1.312,.558,.441,26)
    for s in [-1,1]:
        box(.318*s,-.291,.556,.616,.046,.391,25)
        box(.132*s,-.322,.664,.151,.044,.034,21)
    box(0,0,.774,1.379,.62,.067,20)
    bowl(0,-.024,.807,.443,.267)
    tap(0,.249,.989)


def toilet():
    loft([[(r*.217*cos(i*pi/8),r*.293*sin(i*pi/8),z) for i in range(16)] for r,z in [(.911,0),(.798,.232),(1,.306)]],21)
    bowl(0,-.046,.229,.245,.323)
    box(0,.287,.431,.398,.179,.709,20)
    box(0,.287,.786,.433,.201,.042,21)
    for s in [-1,1]:
        box(s*.039,.29,.814,.067,.068,.017,18 if s==1 else 19)


def radiator():
    for s in [-1,1]:
        pot(.374*s,0,0,[(0,.047),(1.72,.047)],18,8)
    for i in range(14):
        z=.212+i*.093+(i//7)*.142
        rod((-.377,0,z),(.377,0,z),.029,19,8)
    box(-.049,-.052,1.133,.424,.032,.694,26)
    box(-.049,.041,1.213,.424,.039,.534,26)
    box(-.049,0,1.475,.422,.131,.047,26)
    for z in [.828,.875]:
        box(-.049,-.071,z,.424,.012,.021,21)


def mirror():
    box(0,0,.411,1.103,.184,.822,25)
    for s in [-1,1]:
        box(s*.269,-.098,.415,.519,.039,.757,19)
        box(s*.269,-.119,.674,.497,.008,.193,20)
    box(0,-.054,.841,1.203,.266,.063,21)


def bath():
    for s in [-1,1]:
        for t in [-1,1]:
            pot(.38*s,.157*t,0,[(0,.078),(.186,.058)],18,8)
    for i in range(24):
        a,b=i*pi/12,(i+1)*pi/12
        loft([[(r*.962*cos(t),r*.469*sin(t),h+(.131*cos(t)**4 if h>.3 else 0)) for r,h in [(.634,.117),(.557,.206),(.899,.573),(1,.573)]] for t in [a,b]],21)
    loft([[(r*.962*cos(i*pi/12),r*.469*sin(i*pi/12),z) for i in range(24)] for r,z in [(.642,.111),(.583,.209)]],20)
    pot(0,.455,0,[(0,.081),(.046,.082),(.071,.034),(.602,.034)],18,8)
    tap(0,.455,.593)


items={
    shower:("Walk in shower","rain stall",None,(0,1.462,0,0)),
    vanity:("Washstand","floating vanity",(1.338,.831,.574),(-1.799,1.639,0,0)),
    mirror:("Mirror cabinet","wall storage",None,(-1.799,1.815,1.323,0)),
    toilet:("Dual flush","porcelain toilet",(.449,.664,.69),(-1.544,.028,0,0)),
    radiator:("Heated rail","towel warmer",(.804,1.716,.118),(1.935,1.781,0,0)),
    bath:("Soaking tub","oval bath",(1.739,.588,.872),(2.033,-.712,0,0)),
}
proxies={"shower":[proxy(.674*s,1.098,0,.079,2.196,1.302) for s in [-1,1]]+[proxy(0,1.096,-.609,1.263,2.192,.081)]}
route_height=1.001
route=[(0,2.396),(0,-1.469)]
