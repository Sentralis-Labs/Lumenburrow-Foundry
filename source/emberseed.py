"""Emberseed. Cloth row spice stand."""
title="Emberseed   /   Spice quarter"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("322131 5e3030 89432f b36237 cd8646 e9b668 f9dfa4 652038 a43133 e74f2b f28720 f8c62e 194642 378074 5b6373".split())
theme=["medieval","market"]
category="structure"


def cones():
    pot(0,0,0,[(0,.538),(.088,.536),(.147,.469),(.337,.459)],18,12)
    pot(0,0,.33,[(0,.584),(.06,.604),(.103,.57)],28,12)
    for j in range(5):
        a=j*pi*.4
        x,y=.382*cos(a),.382*sin(a)
        pot(x,y,.433,[(0,.131),(.147,.204),(.163,.206)],21,10)
        pot(x,y,.596,[(0,.181),(.195+j%2*.063,.028)],23+j,10)
    pot(0,0,.433,[(0,.147),(.364,.149),(.471,.237)],29,10)
    pot(0,0,.904,[(0,.209),(.27,.021)],27,10)


def ginger():
    pot(0,0,0,[(0,.292),(.118,.421),(.118,.382),(.053,.278)],28,12)
    for j in range(3):
        y=.16*(j-1)
        a=(-.239+.03*j,y,.126)
        b=(.193,y+.027,.14+.023*j)
        rod(a,b,.085,21,8)
        for k in range(3):
            x=-.167+.154*k
            tip=(x+.077,y-.054,.215+.043*((k+j)%3))
            rod((x,y,.13),tip,.065,20+(k+j)%2,7)
            rod(tip,(tip[0]+.011,tip[1],tip[2]+.019),.048,22,7)


def bark():
    for j in range(7):
        x=.147*cos(j*pi/3) if j<6 else 0
        y=.147*sin(j*pi/3) if j<6 else 0
        h=.68+.068*((j*2)%5)
        pot(x,y,0,[(0,.072),(h,.072),(h,.044),(h-.091,.044)],18+j%2,9)
        pot(x,y,h-.096,[(0,.044),(.009,.044)],16,9)
    for z in [.164,.493]:
        pot(0,0,z,[(0,.223),(.052,.221)],21,12)


def peppers():
    for x in [-.649,.649]:
        box(x,0,.049,.123,.529,.098,17)
        box(x,0,.811,.082,.093,1.524,18)
    box(0,0,1.55,1.473,.082,.073,20)
    for j in range(4):
        x=(j-1.5)*.309
        rod((x,0,.406-.071*(j%2)),(x,0,1.551),.012,22)
        for i in range(7):
            z=1.464-i*.155-.071*(j%2)
            s=1 if (i+j)%2 else -1
            rod((x,0,z),(x+s*.061,-.047,z-.062),.021,28)
            loft([[(x+s*u+r*cos(a*pi/3),-.071+r*sin(a*pi/3),z+h) for a in range(6)]
                  for u,r,h in [(.134,.008,-.254),(.084,.054,-.103),(.062,.036,-.046)]],24+j%2)


def scoops():
    box(0,0,.058,.783,.376,.116,18)
    for i in range(3):
        x=(i-1)*.239
        box(x,.036,.218,.191,.213,.231,19)
        rod((x,0,.329),(x,-.054,.566+i*.073),.026,21,7)
        pot(x,-.068,.526+i*.073,[(0,.048),(.12,.107),(.182,.114),(.182,.083),(.094,.068)],29,9)


def saffron():
    box(0,0,.078,1.078,.679,.156,17)
    for i in range(3):
        x=(i-1)*.337
        pot(x,0,.156,[(0,.131),(.227,.143),(.28,.154)],28,10)
        pot(x,0,.436,[(0,.151),(.049,.116)],23,10)
        for j in range(12):
            a=j*2.39
            u,v=x+.032*j**.5*cos(a),.032*j**.5*sin(a)
            rod((u,v,.474),(u+.041,v+.016,.543+.023*(j%3)),.012,24+(i+j)%3)
    for y in [-.257,.257]:box(0,y,.134,1.067,.053,.124,21)


items={
    cones:("Spice tower","powder cones",(1.031,.763,1.031),(-1.876,1.279,0,0)),
    ginger:("Ginger dish","fresh rhizomes",None,(0,1.279,0,0)),
    bark:("Cinnamon sheaf","rolled bark",None,(1.876,1.279,0,0)),
    peppers:("Pepper strings","drying chillies",(1.367,1.537,.217),(-1.876,-1.116,0,0)),
    scoops:("Scoop caddy","wooden handles",None,(0,-1.116,0,0)),
    saffron:("Saffron pots","loose threads",None,(1.876,-1.116,0,0)),
}
route=[(-3,0),(3,0)]
