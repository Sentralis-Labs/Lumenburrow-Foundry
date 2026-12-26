from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","moth","sanctuary"]


def pinnacle(x,y,z,r,h):
    pot(x,y,z,[(0,.87*r),(.12*h,r),(.161*h,.684*r),(.856*h,.117*r),(h,.023*r)],19,6)
    pot(x,y,z+.704*h,[(0,.337*r),(.047*h,.338*r)],31,6)


def lancet(x,y,z,r,h,c,d=.079):
    for s in (-1,1):
        for j in range(6):
            t,u=j*pi/18,(j+1)*pi/18
            def edge(a,k):
                return (x+s*(r*(2*cos(a)-1)+k*(1-a*3/pi)),z+h*sin(a)/sin(pi/3)+k*sin(a))
            points=[edge(t,0),edge(u,0),edge(u,.198*r),edge(t,.198*r)]
            loft([[(a,b,g) for a,g in points[::s]] for b in (y-d,y+d)],c+j%2)


title="Gothic Moth Sanctuary"
category="structure"


def gem(x,y,z,r,c):
    pot(x,y,z,[(0,.14*r),(r,r),(2*r,.14*r)],c,6)


def support(x,y):
    pot(x,y,0,[(0,.478),(.19,.479),(.339,.321),(.479,.281)],18,8)
    pot(x,y,.407,[(0,.238),(1.09,.194),(1.274,.301)],20,8)
    for z in (.478,1.439):pot(x,y,z,[(0,.272),(.089,.271)],29,8)


def cap():
    pot(0,0,1.626,[(0,.293),(.185,.632),(.287,.632),(.374,.542)],19,12)
    pot(0,0,1.84,[(0,.647),(.036,.653)],29,12)


def perch():
    support(0,0)
    cap()
    for j in range(5):
        a=j*2*pi/5
        x,y=.388*cos(a),.388*sin(a)
        rod((x*.416,y*.416,.931),(x,y,1.748),.057,18,5)
        gem(x,y,1.552,.103,32)


def altar():
    pot(0,0,0,[(0,.714),(.147,.716),(.313,.552)],18,10)
    for j in range(6):
        a=j*pi/3
        x,y=.411*cos(a),.411*sin(a)
        rod((x,y,.268),(.339*x,.339*y,1.676),.097,19,7)
        pot(x,y,.288,[(0,.117),(.16,.109)],29,7)
    gem(0,0,.626,.382,27)
    pot(0,0,.238,[(0,.092),(1.427,.084)],17,6)
    cap()


def shrine():
    support(0,0)
    cap()
    for s in (-1,1):
        x=s*.622
        rod((s*.119,0,.761),(x,.461,1.741),.084,17,6)
        pot(x,.461,1.598,[(0,.125),(1.167,.125)],19,6)
        pinnacle(x,.461,2.719,.194,.672)
        gem(x,.329,2.087,.119,34)
    lancet(0,.461,2.573,.622,.731,20,.096)


def entry():
    for x in (-1.697,1.697):
        support(x,0)
        pot(x,0,1.527,[(0,.259),(1.496,.228)],19,8)
        pot(x,0,2.543,[(0,.381),(.135,.388)],21,8)
        pinnacle(x,0,2.991,.321,1.253)
        gem(x,-.228,1.741,.234,32)
    lancet(0,0,2.614,1.592,1.322,18,.198)
    lancet(0,-.166,2.619,1.511,1.191,30,.09)
    gem(0,-.207,3.519,.198,29)


def lamp():
    support(0,0)
    pot(0,0,1.569,[(0,.319),(.173,.482),(.239,.482)],17,8)
    gem(0,0,1.731,.431,32)
    for j in range(6):
        a=j*pi/3
        rod((.426*cos(a),.426*sin(a),1.771),(.262*cos(a),.262*sin(a),2.628),.047,29,5)
    pinnacle(0,0,2.525,.447,1.001)


def pool():
    pot(0,0,0,[(0,1.268),(.143,1.266),(.218,1.163)],18,12)
    pot(0,0,.204,[(0,1.134),(.037,1.148)],31,12)
    for i in range(12):
        a=i*pi/6
        x,y=1.086*cos(a),1.086*sin(a)
        pot(x,y,.201,[(0,.167),(.164,.13)],19,6)
        gem(x,y,.341,.098,35 if i%2 else 32)
    for i in range(8):
        a=i*pi/4
        rod((0,0,.224),(.701*cos(a),.701*sin(a),.257),.033,29,5)


items={
    perch:("Verdigris wing perch","roost",(1.019,2,.993),(-4.123,2.891,0,0)),
    altar:("Suspended ruby perch","ruby",(1.141,2,1.139),(0,2.891,0,0)),
    shrine:("Sapphire niche perch","niche",(1.247,2,1.193),(4.123,2.891,0,0)),
    entry:("Processional threshold","gate",None,(-4.123,-2.891,0,0)),
    lamp:("Chrysalis lantern","light",(.774,2.918,.774),(0,-2.891,0,0)),
    pool:("Moon reflection pool","pond",(2.381,.268,2.381),(4.123,-2.891,0,0)),
}
proxies={"entry":[proxy(x,1.342,0,.748,2.684,.743) for x in (-1.697,1.697)]+[proxy(0,3.35,0,3.935,1.332,.524)]}
route=[(-6.723,0),(6.725,0)]
