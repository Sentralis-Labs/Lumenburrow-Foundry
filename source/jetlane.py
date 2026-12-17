"""Jetlane. Modular wash tunnel."""
title="Jetlane   /   Wash tunnel"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
category="structure"
theme=["modern","urban"]
palette.extend("182336 31435b 617897 a2bbcb dce6eb 0f477e 106ec0 2baad2 83e3e1 218d76 7ed876 fcb638 e96132 bd304f".split())


def cap(x,y,z,r,c):
    rod((x,y,z),(x,y-.053,z),r,c,10)


def bolt(x,y):
    box(x,y,.068,.531,.79,.136,16)
    for s in (-1,1):
        for t in (-1,1):pot(x+s*.19,y+t*.306,.127,[(0,.032),(.046,.032)],19,6)


def gantry(w=1.764):
    for x in (-w,w):
        bolt(x,0)
        box(x,0,1.689,.338,.462,3.16,21)
        box(x,-.236,1.532,.227,.029,2.56,23)
        for z in [.26,.42,2.829]:box(x,0,z,.369,.501,.082,20)
    box(0,0,3.228,2*w+.404,.565,.382,22)
    box(0,-.291,3.228,2*w+.217,.028,.146,24)


def spray():
    gantry()
    for s in [-1,1]:
        box(s*1.542,0,1.538,.118,.206,2.779,19)
        for j in range(7):
            z=.433+.38*j
            rod((s*1.515,0,z),(s*1.343,-.071,z+.063),.079,27,8)
    for x in range(-4,5):pot(x*.292,0,2.849,[(0,.062),(.19,.113)],18,8)


def rollers():
    for s in [-1,1]:
        x=1.73*s
        bolt(x,0)
        pot(x,0,.138,[(0,.134),(2.806,.134)],18,10)
        for j in range(10):
            z=.232+j*.247
            pot(x,0,z,[(0,.582),(.143,.671),(.239,.511)],22+j%3,8)
        pot(x,0,2.741,[(0,.28),(.362,.28)],21,10)
        pot(x,0,3.102,[(0,.254),(.083,.223)],27,10)


def brush():
    gantry()
    rod((-1.711,0,2.446),(1.711,0,2.446),.126,17,10)
    for i in range(12):
        x=-1.5+i*.25
        rod((x,0,2.446),(x+.241,0,2.446),.553,23 if i%3 else 21,12)
    for x in [-1.767,1.767]:
        cap(x,-.257,2.446,.282,16)
        cap(x,-.307,2.446,.192,27)


def blower():
    gantry()
    for j in [-1,0,1]:
        x=j*.927
        rod((x,.436,3.113),(x,-.417,3.113),.443,17,12)
        cap(x,-.416,3.113,.399,19)
        cap(x,-.46,3.113,.334,16)
        for k in range(6):
            a=k*pi/3
            rod((x,-.522,3.113),(x+.317*cos(a),-.522,3.113+.317*sin(a)),.038,18)
        cap(x,-.52,3.113,.106,27)
        box(x,0,2.551,.352,.501,.36,18)
        box(x,0,2.343,.751,.598,.119,19)


def rails():
    for s in (-1,1):
        box(1.173*s,0,.056,.154,4,.112,18)
        box(1.173*s,0,.124,.104,4,.024,27)
        for i in range(8):
            box(s*1.173,-1.75+.5*i,.138,.103,.249,.004,16)


def exitlight():
    bolt(0,0)
    box(0,0,.87,.126,.127,1.57,19)
    box(0,0,1.926,.536,.315,1.127,16)
    for j in range(3):
        z=1.594+j*.327
        cap(0,-.161,z,.147,26 if j==0 else 17)
        box(0,-.215,z+.158,.389,.278,.027,18)


items={
    spray:("Spray arch","brass jets",None,(0,-6,0,0)),
    rollers:("Side rollers","paired drums",None,(0,-2,0,0)),
    brush:("Top brush","overhead axle",None,(0,2,0,0)),
    blower:("Dryer","three blowers",None,(0,6,0,0)),
    exitlight:("Exit light","green signal",(.506,2.442,.332),(1.735,8.543,0,0)),
    rails:("Guide rails","threshold stripes",None,[(0,y,0,0) for y in [-6,-2,2,6]]),
}
def frame(bottom):
    return [proxy(x,1.555,0,.441,3.11,.54) for x in [-1.764,1.764]]+[proxy(0,(3.42+bottom)/2,0,3.084,3.42-bottom,.612)]


proxies={
    "spray":frame(2.841),
    "brush":frame(1.899),
    "blower":frame(2.281),
    "rails":[proxy(x,.069,0,.154,.138,4) for x in [-1.173,1.173]],
    "rollers":[proxy(x,1.623,0,1.285,2.786,1.282) for x in [-1.73,1.73]]+
              [proxy(x,.114,0,.52,.228,.776) for x in [-1.73,1.73]],
}
route=[(0,9),(0,-9)]
