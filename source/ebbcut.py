"""Ebbcut. Canoe-scale estuary channel and wet silt shelves."""
title="Ebbcut   /   Outgoing tide"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("352d30 523d39 74523e 926544 b28658 d4ac79 33585c 38726c 488a7e 79ad92 465032 71783d a3a953".split())
theme=["nature","estuary"]
category="structure"
water=.242


def banks(offset=0):
    box(0,0,.068,4,4,.136,17)
    loft([[(x,y,z) for x,y in [(-1.227,-2),(1.227,-2),(1.713,-1.5),(1.713,1.5),(1.227,2),(-1.227,2),(-1.713,1.5),(-1.713,-1.5)]] for z in [.136,.242]],23)
    for s in [-1,1]:
        for i in range(8):
            y=i*.5-2
            def edge(y):
                return s*(1.227+(.164 if s==1 else .09)*sin(pi*y))+offset*sin((y+2)*pi/4)
            a,b=edge(y),edge(y+.5)
            q=[(a,y),(2*s,y),(2*s,y+.5),(b,y+.5)][::s]
            loft([[(x,u,z) for x,u in q] for z in [.115,.407]],18)
            loft([[(x,u,z) for x,u in q] for z in [.405,.461]],19+(i%3==1))
        for i in range(4):
            box(.573*s,(i-1.5)*.979,.243,.034,.276+.062*i,.005,24+i%2)


def reed(x,y):
    for j in range(6):
        a=j*pi/3
        rod((x,y,.411),(x+.135*cos(a),y+.139*sin(a),.692+.144*(j%3)),.033,26+j%3)


def meander():
    banks(.34)
    for j in range(6):
        reed(-1.541+.169*(j%2),-1.54+j*.6)
    for j in range(3):
        pot(-1.11,-.619+j*.47,.37,[(0,.162),(.242,.089)],17,6)


def ledge():
    banks()
    for j in range(5):
        y=(j-2)*.675
        pot(1.534,y,.391,[(0,.26),(.419,.348),(.529,.331)],17+j%2,6)
        pot(1.413,y,.851+.037*(j%2),[(0,.497),(.227,.464)],20,7)
    reed(-1.663,.919)


def fan():
    banks()
    for j in range(6):
        x=-1.223+.089*j
        pot(x,.255*j-.67,.166,[(0,.561-j*.061),(.334-j*.043,.519-j*.052)],20+j%2,8)
    for j in range(7):
        pot(-1.373,j*.312-1.235,.437,[(0,.121),(.088,.059)],17,5)


def snag():
    banks()
    rod((1.733,-1.269,.549),(.887,.867,.327),.143,17,7)
    for i in range(5):
        x=1.45-.104*i
        y=-.583+.26*i
        rod((x,y,.453),(x-.32,y+.437,.764+.171*(i%3)),.062,18,5)
    reed(-1.586,-1.338)


def shallows():
    banks()
    for s in [-1,1]:
        for j in range(4):
            pot((.737+.289*j)*s,.221*(j%2),.166,[(0,.214),(.185+j*.044,.168)],16+j%3,7)
    for s in [-1,1]:
        box(0,s*.51,.244,1.282,.036,.007,25)


def landing():
    banks()
    for j in range(3):
        h=.314+j*.193
        box(-.876-j*.348,0,h/2,.344,1.376,h,18+j)
    for s in [-1,1]:
        pot(-1.741,s*1.221,.421,[(0,.216),(.494,.164)],18,6)
        pot(-1.741,s*1.221,.912,[(0,.171),(.106,.163)],21,6)
        reed(1.663,s*.918)


items={
    meander:("Reed bend","meander reeds",None,(-10,0,0,90)),
    ledge:("Undercut","eroded bluff",None,(-6,0,0,90)),
    fan:("Silt fan","outwash delta",None,(-2,0,0,90)),
    snag:("Snared limb","root snag",None,(2,0,0,90)),
    shallows:("Tidal ford","stone step",None,(6,0,0,90)),
    landing:("Clay landing","cut stair",None,(10,0,0,90)),
}
proxies={}
for m in items:
    p=[proxy(0,.068,0,4,.136,4)]
    for s in [-1,1]:
        h=.921 if m==ledge and s==1 else .325
        p.append(proxy(1.613*s,.136+h/2,0,.774,h,4))
    proxies[m.__name__]=p
proxies["snag"].append(proxy(.936,.488,-.443,.347,.654,1.676))
proxies["fan"].append(proxy(-.969,.286,.142,.52,.3,1.733))
for s in [-1,1]:
    proxies["shallows"].append(proxy(.866*s,.246,-.113,.568,.22,.515))
proxies["landing"].append(proxy(-.964,.248,0,.516,.224,1.376))
route_height=water+.928
route=[(-11.543,0),(11.543,0)]
