"""Bankroot. Turf cellar kit."""
title="Bankroot   /   Earthen stores"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("342533 58372f 774733 965a36 c68147 dca360 f1d798 305341 54753b 819742 b6be62 762d42 a84154 d55e36 ff8c35".split())
category="structure"
theme=["rural","medieval"]


def root(x,y,z,r,c):
    pot(x,y,z,[(0,r*.244),(r*.912,r),(1.654*r,r*.64)],c,7)


def leaves(x,y,z,r,n):
    for j in range(n):
        a=j*2*pi/n
        loft([[(x+r*(u*cos(a)-i*w*sin(a)),y+r*(u*sin(a)+i*w*cos(a)),z+r*(h+k*d))
               for i,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for u,w,h,d in [(0,.056,0,.048),(.603,.342,.711,.082),(1,.032,.976+j%2*.364,.027)]],23+j%4)

def corridor():
    box(0,0,.1,3.6,3,.2,17)
    for j in range(12):
        box(0,(j-5.5)*.25,.231,3.052,.25,.062,18+min(j,11-j)%2)
    for x in [-1.664,1.664]:
        box(x,0,1.46,.272,3,2.52,17)
        for z in [.591,1.433,2.275]:box(x,0,z,.336,3,.116,19)
    for y in [-.867,.867]:
        box(0,y,2.644,3.19,.159,.152,19)
        for x in [-1.423,1.423]:
            box(x,y,1.413,.176,.164,2.315,20)
            rod((x,y,2.357),(.653*x,y,2.623),.072,18)


def entry():
    corridor()
    for s in [-1,1]:
        loft([[(x*s,y,z) for x,z in [(1.8,.006),(1.8,2.911),(2.17,2.721),(3.56,.006)]]
              for y in [-1.5*s,1.5*s]],18)
        rod((2.165*s,0-1.416,2.718),(3.557*s,-1.416,.091),.139,23,6)
        box(1.463*s,-1.381,1.463,.136,.189,2.511,19)
    box(0,0,2.82,3.611,3,.202,18)
    box(0,0,2.971,3.986,3,.102,24)
    for x in [-1.743,-.955,.414,1.552]:leaves(x,-.661,3.004,.244,5)
    box(0,-1.416,2.684,3.238,.167,.19,20)


def aisle():
    corridor()
    for s in [-1,1]:
        for j in range(7):
            box(1.523*s,.351*(j-3),1.411,.069,.32,2.291,18+j%2)


def rootbin():
    for x in [-.668,.668]:
        for y in [-.381,.381]:box(x,y,.554,.098,.092,1.108,17)
    for j in range(5):
        for s in [-1,1]:
            box(0,.394*s,.237+j*.177,1.312,.057,.123,19)
            box(.683*s,0,.237+j*.177,.069,.733,.123,18)
    box(0,0,.507,1.278,.721,.778,17)
    for j in range(5):
        for i in range(3):
            root((j-2)*.246,(i-1)*.227,.837,.143,20+(i+j)%2)


def clamp():
    box(0,0,.128,1.432,.882,.256,17)
    for s in [-1,1]:
        box(s*.652,0,.721,.091,.807,1.441,18)
        for y in [-.35,.35]:box(s*.652,y,1.48,.107,.105,.212,19)
    for j in range(8):
        box(0,0,.287+.124*j,1.21,.794,.117,20+j%2)
    box(0,0,1.326,1.49,.941,.134,19)
    for x in [-.423,.423]:
        box(x,0,.785,.064,1.011,1.266,5)
        box(x,-.516,.883,.139,.048,.221,6)


def hatch():
    box(0,0,.127,1.752,1.291,.254,17)
    for j in range(8):box((j-3.5)*.204,0,.296,.2,1.188,.09,19+j%2)
    for x in [-.587,.587]:
        box(x,0,.359,.114,1.237,.056,5)
        rod((x-.113,.538,.39),(x+.113,.538,.39),.079,6,8)
    for x in [-.146,.146]:box(x,-.407,.407,.052,.062,.145,5)
    box(0,-.407,.482,.349,.068,.058,6)


def hanging():
    for y in [-.222,0,.222]:box(0,y,.041,1.473,.213,.082,19)
    for x in [-.691,.691]:
        for y in [-.282,.282]:
            rod((x,y,.026),(x*.867/.691,0,1.352),.028,21)
        box(x,0,.1,.056,.682,.063,17)
    for x in [-.409,0,.409]:
        for j in range(5):
            a=j*pi*.4
            root(x+.131*cos(a),.142*sin(a),.081,.096,21)
        pot(x,0,.196,[(0,.19),(.134,.12),(.231,.048)],22,7)


items={
    entry:("Turf entrance","grass bank",None,(0,-3,0,0)),
    aisle:("Braced aisle","lined gallery",None,[(0,y,0,0) for y in [0,3]]),
    rootbin:("Root bin","air slats",(1.376,1.068,.791),(-5.367,.716,0,0)),
    clamp:("Wall clamp","insulated sides",(1.424,1.452,.954),(3.684,3.127,0,0)),
    hatch:("Insulated hatch","iron hinges",(1.738,.349,1.276),(3.658,.081,0,0)),
    hanging:("Suspended shelf","garlic bunches",None,(-.967,3,1.216,90)),
}
def passage():
    return [proxy(0,.131,0,3.6,.262,3)]+[proxy(x,1.426,0,.443,2.499,3) for x in [-1.569,1.569]]
proxies={"entry":passage()+[proxy(0,2.761,0,3.577,.465,3)]+[proxy(x,.91,0,1.052,1.82,3) for x in [-2.326,2.326]],"aisle":passage()}
route=[(0,4.22),(0,-4.22)]
route_height=1.184
