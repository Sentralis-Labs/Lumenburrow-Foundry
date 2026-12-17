"""Boughshell. A split collar house in the tree crowns."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Boughshell   /   Treetop home"
palette.extend("372635 573342 834943 b86a47 db955a f4ca74 ffe7a7 1f454b 286459 539452 92bf55 d1d95f".split())


def collar():
    pot(0,0,0,[(0,.804),(.331,.607),(1.049,.517)],17,10)
    for j in range(10):
        a=j*pi/5
        rod((.55*cos(a),.55*sin(a),.24),(1.417*cos(a),1.417*sin(a),1.039),.109,18,6)
        b=a+pi/5
        loft([[(r*cos(t),r*sin(t),h) for r,t in [(.474,a),(.683,a),(.683,b),(.474,b)]] for h in [.576,.921]],19+(j//5))
        pot(.627*cos(a),.627*sin(a),.471,[(0,.082),(.563,.061)],21,6)


def deck():
    for j in range(8):
        a,b=pi*(j-.5)/4,pi*(j+.5)/4
        loft([[(r*cos(t),r*sin(t),z) for r,t in [(.423,a),(2.28,a),(2.28,b),(.423,b)]] for z in [0,.16]],19+j%2)
        rod((2.19*cos(a),2.19*sin(a),.073),(2.19*cos(b),2.19*sin(b),.073),.069,17,6)
    pot(0,0,0,[(0,.427),(.16,.427)],21,8)


def pod():
    for j in range(-1,9):
        a,b=pi*(j-1)/6,pi*j/6
        loft([[(r*cos(t),r*sin(t),z) for r,t in [(w-.11,a),(w,a),(w,b),(w-.11,b)]]
              for w,z in [(1.396,0),(1.599,1.147),(1.397,2.284)]],18+(j%2))
        rod((1.393*cos(a),1.393*sin(a),.045),(1.61*cos(a),1.61*sin(a),1.153),.061,17,6)
        rod((1.61*cos(a),1.61*sin(a),1.153),(1.393*cos(a),1.393*sin(a),2.282),.061,17,6)
    for s in (-1,1):
        rod((.702*s,-1.214,2.225),(.702*s,-1.214,.076),.093,21,6)
        rod((1.173*s,-1.167,1.338),(.934*s,-.901,1.338),.32,17,12)
        rod((1.194*s,-1.188,1.338),(1.163*s,-1.15,1.338),.236,22,12)
    box(0,-1.211,2.173,1.523,.211,.206,20)


def leaf():
    pot(0,0,0,[(0,1.471),(.211,1.505),(.506,1.1),(1.074,.163)],24,12)
    for j in range(12):
        a=j*pi/6
        def v(r,d,h):
            return (r*cos(a)-d*sin(a),r*sin(a)+d*cos(a),h)
        for s in (-1,1):
            for i in range(2):
                p=[(.05,0,1.122),(1.342,0,.665),(2.002,0,.088)]
                loft([[v(r,d,h+k) for r,d,h in (p[i:i+2]+[(1.342,.382*s,.406)])[::s]] for k in [-.088,0]],24+(j%3))
        rod(v(.056,0,1.117),v(1.342,0,.665),.042,26,6)
        rod(v(1.342,0,.665),v(2.002,0,.088),.042,26,6)
    pot(0,0,1,[(0,.224),(.251,.168),(.483,.041)],21,7)


def gallery():
    for j in range(7):
        box((j-3)*.29,0,.08,.29,1.51,.16,19+j%2)
    for s in (-1,1):
        for x in (-.972,0,.972):
            pot(x,s*.708,.159,[(0,.072),(.834,.061),(.972,.092)],17,7)
        box(0,s*.708,.986,2.061,.114,.105,21)
        rod((-.972,s*.708,.461),(.972,s*.708,.461),.045,25,6)
        rod((.976,s*.582,.158),(.976,s*.582,.986),.063,18,6)
    box(.977,0,.991,.131,1.512,.124,21)


def stair():
    for i in range(8):
        box(0,(i-3.5)*.302,.15*i+.075,1.447,.302,.15,18+i%2)
        for s in (-1,1):
            box(.612*s,(i-3.5)*.302,.075*(i+1)-.016,.104,.172,.15*(i+1)-.032,17)
    for s in (-1,1):
        for i in (0,4,7):
            pot(s*.664,(i-3.5)*.302,.15*i+.13,[(0,.056),(.877,.048)],20,6)
        rod((s*.664,-1.067,.96),(s*.664,1.067,2.01),.072,26,6)

items={
    collar:("Split trunk collar","brace tree", (1.208,1.04,1.208),(0,0,0,0)),
    deck:("Octagonal deck","house base",(3.991,.16,3.991),(0,0,1.04,0)),
    pod:("Bark pod","roundhouse doorway",None,(0,0,1.2,0)),
    leaf:("Leaf crown","roof canopy",None,(0,0,3.48,0)),
    gallery:("Branch gallery","lookout platform",None,(3.121445,0,1.04,0)),
    stair:("Branch stair","tree steps",None,(0,-3.314445,0,0)),
}
proxies={
    "pod":[proxy(0,1.138,-1.342,2.111,2.276,.266),proxy(0,2.19,1.212,1.601,.207,.204)]+[proxy(s*1.321,1.13,0,.368,2.26,1.896) for s in [-1,1]]+[proxy(s*.912,1.128,1.131,.583,2.256,.284) for s in [-1,1]],
    "leaf":[proxy(0,.56,0,2.993,.943,2.993)],
    "gallery":[proxy(0,.08,0,2.03,.16,1.51),proxy(.977,.581,0,.131,.844,1.488)]+[proxy(0,.585,s*.708,2.029,.85,.108) for s in [-1,1]],
    "stair":[proxy(0,.075*(i+1),(3.5-i)*.302,1.447,.15*(i+1),.302) for i in range(8)]
}
route_height=2.12
route=[(0,1.941),(0,-.805)]
