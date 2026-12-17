"""Violetfault. Quartz chambers through blue schist."""
title="Violetfault   /   Amethyst walk"
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("232138 363044 463f57 635270 86748b 382652 623781 9348ad b873cc e7acf1 fcf0fb 64bdba".split())
theme=["fantasy","cavern"]
category="structure"


def point(x,y,z,h,r,dx=0,dy=0,c=23):
    def ring(zf,scale):
        return [(x+zf*dx+scale*r*cos(j*pi/3),y+zf*dy+scale*r*sin(j*pi/3),z+zf*h) for j in range(6)]
    loft([ring(0,.9),ring(.72,1)],c)
    loft([ring(.72,1),ring(.996,.046)],c+1)


def arch():
    for s in [-1,1]:
        x=s*1.731
        pot(x,0,0,[(0,.748),(.537,.646),(2.639,.55),(3.07,.734)],17,7)
        rod((x,0,2.607),(s*.566,0,3.31),.563,18,7)
        for j in range(3):
            point(x+s*(j-1)*.311,-.446,.113,.668+j*.51,.215,.306*s,-.163,22+j)
        pot(x,0,2.866,[(0,.634),(.457,.533)],19,6)
        point(s*1.18,-.248,3.124,.949,.291,s*.384,0,23)
    pot(0,0,2.873,[(0,.744),(.608,.926),(.887,.537)],19,7)
    point(0,-.193,3.54,1.118,.386,0,-.173,24)


def geode():
    pot(0,0,0,[(0,.649),(.361,.948),(.694,.842),(.703,.718)],18,9)
    pot(0,0,.682,[(0,.746),(.063,.684)],21,9)
    for i in range(10):
        a=i*pi/5
        point(.513*cos(a),.513*sin(a),.711,.459+.167*cos(a)+.213*sin(a),.175,-.164*cos(a),-.164*sin(a),22+i%3)
    for i in range(4):
        point(.133*cos(i*pi/2),.133*sin(i*pi/2),.731,.177+.053*i,.092,0,0,23)


def column():
    pot(0,0,0,[(0,.779),(.377,.843),(.654,.526)],17,7)
    point(0,0,.41,3.336,.511,-.371,.232,22)
    for i in range(7):
        a=i*2*pi/7
        point(.489*cos(a),.489*sin(a),.272,1.476+.702*cos(a),.236,.47*cos(a),.47*sin(a),22+i%3)


def seam():
    for j in range(4):
        x=(j-1.5)*.694
        pot(x,0,0,[(0,.683),(.582,.617),(.881+.175*j,.418)],17+j%3,6)
        point(x,-.468,.157,.494+.171*j,.134,.166,-.148,23)
    rod((-1.371,-.511,.351),(1.217,-.472,1.098),.071,25,5)
    rod((-.979,-.436,.119),(.213,-.481,.804),.048,24,4)


def mirror():
    pot(0,0,0,[(0,1.011),(.193,1.199),(.28,1.094)],19,10)
    pot(0,0,.264,[(0,.967),(.052,.94)],27,10)
    for j in range(8):
        a=j*pi/7
        x=.943*cos(a)
        y=.941*sin(a)
        point(x,y,.192,.388+.663*sin(a),.18,.189*cos(a),.29*sin(a),23+j%2)


def tooth():
    pot(0,0,0,[(0,.644),(.254,.591),(.467,.256)],16,6)
    rod((-.413,0,.251),(.847,0,1.011),.291,22,6)
    rod((.844,0,1.008),(.889,0,1.039),.256,25,6)
    for j in range(4):
        point(-.328+.177*j,-.248,.145,.373+j*.036,.084,-.172,-.213,23)


items={
    arch:("Amethyst arch","quartz passage",None,(0,1.17,0,0)),
    geode:("Split nodule","hollow lining",(1.54,.852,1.538),(-2.713,-1.068,0,0)),
    column:("Prism spire","crystal cluster",(1.29,2.967,1.276),(-3.817,1.346,0,0)),
    seam:("Exposed lode","rock seam",(2.996,1.047,1.071),(4.406,1.326,0,0)),
    mirror:("Quartz spring","pool crown",(2.163,.303,2.163),(2.027,-1.396,0,0)),
    tooth:("Sheared crystal","broken spur",(1.19,.633,.757),(4.415,-1.17,0,0)),
}
proxies={"arch":[proxy(s*1.731,1.316,0,1.42,2.632,1.288) for s in [-1,1]]+[proxy(0,3.061,0,4.021,.858,1.132)]}
route=[(0,3.278),(0,-3.12)]
