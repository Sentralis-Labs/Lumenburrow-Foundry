"""Shellbarter. A reef bazaar."""
title="Shellbarter   /   Lagoon market"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["fantasy","coastal"]
palette.extend("1b394a 205666 278882 72d1ad c4eecc fae8bb f4ac71 d75c55 903c5e 593657 967098 e6abb1".split())


def pearl(x,y,z,r):
    pot(x,y,z-r,[(0,.29*r),(.48*r,.87*r),(1.16*r,r),(1.76*r,.718*r),(2*r,.236*r)],21,8)


def frond(x,y,z,h,c):
    rod((x,y,z),(x-.09*h,y,z+.62*h),.047*h,c,6)
    for s in [-1,1]:
        rod((x-.078*h,y,z+.43*h),(x+s*.214*h,y,z+.694*h),.063*h,c,5)
        rod((x+s*.214*h,y,z+.68*h),(x+s*.202*h,y,z+(.901+.099*s)*h),.059*h,c,5)


def clam():
    pot(0,0,0,[(0,.749),(.483,.404),(.781,.988),(.861,1.101)],26,12)
    pot(0,0,.846,[(0,.946),(.054,.951)],21,14)
    for i in range(11):
        a=i*pi/10
        rod((0,.718,.832),(1.062*cos(a),.918,.954+1.11*sin(a)),.185,27 if i%2 else 26,8)
    for i in range(6):
        pearl(.581*cos(i*pi/3),.566*sin(i*pi/3),1.022,.138)


def kelp():
    for s in [-1,1]:
        rod((s*.421,0,.553),(s*.552,0,.553),.553/cos(pi/12),17,12)
        rod((s*.546,0,.553),(s*.623,0,.553),.149,21,9)
    for i in range(8):
        x=-.424+i*.106
        rod((x,0,.553),(x+.111,0,.553),.37+.025*(i%2),18+i%2,10)
    for s in [-1,1]:
        box(0,s*.272,.043,1.145,.141,.086,16)
    rod((.326,-.334,.449),(.464,-.701,.047),.048,18,7)


def fan():
    for s in [-1,1]:
        pot(s*1.404,0,0,[(0,.373),(.282,.266),(2.231,.121)],17,7)
        frond(s*1.392,0,1.544,1.015,23)
    rod((-1.436,0,2.146),(1.436,0,2.146),.098,16,7)
    for i in range(14):
        a,b=i*pi/14,(i+1)*pi/14
        def tip(t):
            return 1.667*cos(t),-1.55*sin(t),2.222+.333*sin(t)
        loft([[(x,y,z+h) for x,y,z in [(0,0,2.222),tip(b),tip(a)]] for h in [0,.073]],22+i%2)
        rod((0,0,2.289),tip(a),.043,21,6)


def horn():
    pot(0,0,0,[(0,.367),(.141,.292),(.406,.133)],16,8)
    for i in range(9):
        x=-.674+i*.134
        rod((x,0,.52),(x+.141,0,.52),.096+.034*i,21+i%2,10)
        pot(x+.073,0,.577+.031*i,[(0,.067),(.129,.061),(.187,.014)],22,5)
    rod((.457,0,.52),(.699,0,.52),.441,27,10)
    rod((.677,0,.52),(.711,0,.52),.341,24,10)
    rod((.708,0,.52),(.719,0,.52),.214,16,8)


def dollars():
    for s in [-1,1]:
        box(s*.501,0,.601,.119,.14,1.202,17)
        box(s*.501,0,.048,.201,.531,.096,18)
    for i in range(3):
        z=.217+.368*i
        box(0,0,z,1.028,.165,.106,18)
        for j in range(3-i):
            x=.306*(j-1+i*.5)
            rod((x,-.127,z+.094),(x,-.021,z+.094),.156,21,10)
            for k in range(5):
                a=k*pi*.4
                rod((x,-.139,z+.094),(x+.094*cos(a),-.139,z+.094+.094*sin(a)),.021,24,4)


def net():
    for s in [-1,1]:
        for t in [-1,1]:
            pot(.821*s,.822*t,0,[(0,.094),(.914,.067)],17,7)
        for i in range(6):
            a=-.821+i*1.642/6
            for b,c in [(a,a+.274),(a+.274,a)]:
                rod((b,.821*s,.056),(c,.821*s,.793),.023,19)
                rod((.821*s,b,.056),(.821*s,c,.793),.023,19)
            for x,y in [(a+.137,.821*s),(.821*s,a+.137)]:
                pot(x,y,.701,[(0,.052),(.089,.091),(.172,.069)],22,5)
        rod((-.821,.821*s,.794),(.821,.821*s,.794),.038,16)
        rod((.821*s,-.821,.794),(.821*s,.821,.794),.038,16)


items={
    clam:("Clam counter","pearl trade",(1.842,1.013,1.81),(-2.11,1.617,0,0)),
    kelp:("Kelp bobbin","rope drum",(1.09,1.078,.994),(2.883,-.88,0,0)),
    fan:("Fan awning","coral shade",None,(2.676,2.216,0,0)),
    horn:("Triton horn","shell instrument",(1.225,.826,.535),(1.328,-2.856,0,0)),
    dollars:("Sand dollars","shell display",(1.081,1.142,.221),(2.71,1.711,0,0)),
    net:("Lagoon pen","floating net",(1.658,.828,1.654),(-2.287,-1.351,0,0)),
}
proxies={"fan":[proxy(s*1.404,1.132,0,.362,2.264,.383) for s in [-1,1]]+[proxy(0,2.364,.689,3.249,.287,1.642)]}
route=[(0,2.873),(0,-2.632)]
