"""Reefspire. Underwater village."""
title="Reefspire   /   Living streets"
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


def shelter():
    for s in [-1,1]:
        pot(s*1.183,0,0,[(0,.424),(.323,.362),(1.861,.214),(2.431,.196)],23,9)
        for j in range(3):
            a=(j-1)*1.21
            x=s*(1.172+.732*cos(a))
            y=.89*sin(a)
            rod((s*1.183,0,1.269),(x,y,2.164),.156,23,7)
            rod((x,y,2.126),(x,y,2.918+.215*j),.131,22,7)
            frond(x,y,2.674,.888,23)
    pot(0,0,2.341,[(0,.628),(.149,1.965),(.298,1.933),(.698,.231)],18,12)
    pearl(0,0,3.236,.278)


def arch():
    for s in [-1,1]:
        pot(s*1.432,0,0,[(0,.562),(.433,.443),(.596,.31),(1.605,.222)],17,8)
    for i in range(13):
        a,b=i*pi/13,(i+1)*pi/13
        loft([[(r*cos(t),y,1.467+r*sin(t)) for r,t in [(1.218,a),(1.218,b),(1.862,b),(1.862,a)]] for y in [-.329,.329]],26+i%2)
        rod((1.278*cos(a),-.339,1.467+1.278*sin(a)),(1.842*cos(a),-.339,1.467+1.842*sin(a)),.058,21,6)
    pearl(0,-.361,3.041,.337)


def snail():
    pot(0,0,0,[(0,1.367),(.31,1.429),(1.671,1.307),(2.189,.979),(2.469,.513)],22,14)
    for i in range(28):
        def p(t):
            r=1.26-.037*t
            return r*cos(.532*t),r*sin(.532*t),2.044+.068*t
        rod(p(i),p(i+1),.353-.008*i,21+i//6%2,8)
    box(0,-1.294,.754,1.024,.303,1.508,16)
    rod((0,-1.468,1.462),(0,-1.167,1.462),.543,16,12)
    for s in [-1,1]:
        rod((s*.514,-1.449,.01),(s*.514,-1.449,1.47),.072,19,7)
        rod((s*.778,-1.142,1.407),(s*.778,-.881,1.407),.176,17,8)
        rod((s*.778,-1.149,1.407),(s*.778,-1.096,1.407),.126,19,8)
    for i in range(8):
        a,b=i*pi/8,(i+1)*pi/8
        rod((.514*cos(a),-1.449,1.46+.514*sin(a)),(.514*cos(b),-1.449,1.46+.514*sin(b)),.073,19,6)
    pearl(.328,-1.486,.795,.061)


def nursery():
    pot(0,0,0,[(0,.821),(.152,.923),(.302,.883)],17)
    for i in range(7):
        a=i*pi/3
        x,y=(.588*cos(a),.588*sin(a)) if i<6 else (0,0)
        h=.321+.111*(i%3) if i<6 else .811
        pot(x,y,.257,[(0,.146),(h*.753,.133),(h,.263)],26+i%2,8)
        pearl(x,y,h+.374,.2)


def anemone():
    pot(0,0,0,[(0,.552),(.296,.366),(1.832,.19),(2.248,.593),(2.503,1.347)],24)
    for i in range(14):
        a=i*pi/7
        x,y=cos(a),sin(a)
        rod((.211*x,.211*y,2.374),(1.264*x,1.264*y,2.56),.196,23,6)
        rod((1.238*x,1.238*y,2.539),(1.391*x,1.391*y,2.937+.177*sin(3*a)),.144,22,6)
    pearl(0,0,2.712,.408)


def walk():
    for s in [-1,1]:
        for t in [-1,1]:
            pot(s*.744,t*.715,0,[(0,.281),(.613,.178)],17,7)
            frond(s*.933,t*.717,.677,.688,23)
    box(0,0,.569,2,2,.252,18)
    for i in range(5):
        box(0,(i-2)*.4,.745,1.66,.394,.11,20+i%2)


items={
    shelter:("Coral pavilion","branch shelter",None,(-3.96,1.301,0,0)),
    arch:("Oyster portal","pearl arch",None,(0,2.062,0,0)),
    snail:("Spiral cottage","closed shell house",(2.552,2.883,2.692),(3.654,1.406,0,0)),
    nursery:("Pearl nursery","cultivation cups",(1.641,.943,1.636),(3.457,-2.014,0,0)),
    anemone:("Anemone parasol","tentacle shade",(.663,2.183,.681),(-3.857,-2.185,0,0)),
    walk:("Lagoon walk","raised reef path",(2,.8,2),[(0,y,0,0) for y in [-3,-1,1,3]]),
}
proxies={
    "arch":[proxy(s*1.468,1.106,0,.801,2.212,.811) for s in [-1,1]]+[proxy(0,2.989,0,2.147,.632,.655)],
    "shelter":[proxy(s*1.213,1.175,0,.624,2.35,.622) for s in [-1,1]]+[proxy(0,2.699,0,3.509,.713,2.989)],
}
route_height=1.722
route=[(0,3.788),(0,-3.789)]
