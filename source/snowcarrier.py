"""Snowcarrier. Passenger cable line."""
title="Snowcarrier   /   Cable line"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["modern","alpine"]
palette.extend("171e32 33435a 627189 9daec0 d5dee1 f7fcf4 982f3e dc4943 fa9638 fbd65e 245165 499aa4".split())


def octagon(w,d,z):
    return [(w*x,d*y,z) for x,y in [(-.71,-1),(.71,-1),(1,-.66),(1,.66),(.71,1),(-.71,1),(-1,.66),(-1,-.66)]]


def cabin():
    loft([octagon(.989,.679,0),octagon(1.217,.836,.39),octagon(1.209,.83,.846)],23)
    loft([octagon(1.206,.829,.842),octagon(1.143,.798,1.976)],26)
    loft([octagon(1.165,.81,1.953),octagon(1.043,.733,2.239)],23)
    for a,b in zip(octagon(1.206,.829,.834),octagon(1.161,.815,1.991)):
        rod(a,b,.046,20,6)
    for s in [-1,1]:
        box(0,.836*s,1.397,.061,.062,1.147,16)
        box(0,.832*s,.703,1.719,.042,.084,21)
        box(.438*s,-.845,1.186,.781,.053,1.512,27)
        box(.438*s,-.878,.899,.771,.049,.113,21)
        box(.078*s,-.889,1.177,.057,.063,.336,16)
    box(0,0,2.261,1.542,1.002,.059,16)


def hanger():
    box(0,0,.068,1.381,.762,.136,18)
    for s in [-1,1]:
        rod((.571*s,0,.106),(0,.331,.774),.084,17,7)
    rod((0,.331,.714),(0,.331,1.654),.107,17,7)
    for i in range(6):
        a,b=pi*i/6,pi*(i+1)/6
        rod((0,.167+.164*cos(a),1.654+.164*sin(a)),(0,.167+.164*cos(b),1.654+.164*sin(b)),.091,17,6)
    rod((-.343,0,1.651),(.343,0,1.651),.136,24,8)


def tower():
    pot(0,0,0,[(0,.817),(.459,.778),(.561,.432)],19,8)
    pot(0,0,.47,[(0,.356),(5.741,.214)],18,10)
    box(0,0,6.294,.66,4.406,.241,17)
    for s in [-1,1]:
        rod((0,0,4.963),(0,1.607*s,6.228),.122,18,7)
        box(0,s*1.716,6.462,2.348,.152,.198,17)
        for i in range(5):
            x=(i-2)*.464
            rod((x,s*1.723,6.717),(x,s*2.048,6.717),.229,16,12)
            rod((x,s*2.034,6.717),(x,s*2.079,6.717),.128,19,9)
    for i in range(5):
        pot(0,0,.667+.294*i,[(0,.368),(.149,.362)],24 if i%2 else 16,10)


def line():
    rod((-3,0,.045),(3,0,.045),.045/cos(pi/8),16,8)


def bull():
    pot(0,0,0,[(0,.729),(.149,.698),(.266,.354),(.974,.29)],18,10)
    for i in range(16):
        a,b=pi*i/8,pi*(i+1)/8
        rod((1.884*cos(a),1.884*sin(a),.746),(1.884*cos(b),1.884*sin(b),.746),.151,23,8)
        if i%2==0:
            rod((0,0,.746),(1.871*cos(a),1.871*sin(a),.746),.107,17,7)
    pot(0,0,.914,[(0,.383),(.084,.365)],24,12)


def ramp():
    loft([[(x,y,z) for y,z in [(-1.5,0),(1.5,0),(1.5,.48),(-1.5,.036)]] for x in [-1.106,1.106]],18)
    for s in [-1,1]:
        for i in range(5):
            y=(i-2)*.716
            box(.991*s,y,.711+.148*y,.064,.064,.954,17)
        rod((.991*s,-1.493,.965),(.991*s,1.493,1.407),.062,24,6)


items={
    cabin:("Alpine cabin","passenger gondola",(2.213,2.269,1.493),(-.375,-1.884,3.0415,0)),
    hanger:("Curved hanger","cable clamp",None,(-.375,-1.884,5.332,0)),
    tower:("Sheave mast","support pylon",(.816,6.394,.81),(-4.242,0,0,0)),
    line:("Haul line","six meter span",None,[(x,s*1.884,6.938,0) for s in [-1,1] for x in [-3,3]]),
    bull:("Return wheel","terminal bullwheel",(3.341,.944,3.343),(2.688,1.764,0,0)),
    ramp:("Station ramp","boarding incline",None,(-1.829,-.719,0,0)),
}
proxies={"ramp":[proxy(0,(.036+.037*(i+1))/2,1.375-i*.25,2.212,.036+.037*(i+1),.25) for i in range(12)]}
route=[(-5.643,2.816),(5.872,2.816)]
