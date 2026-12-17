"""Vaultsilk. Circus ring apparatus."""
title="Vaultsilk   /   Ring acts"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("341d42 5e2753 9a2a46 d33c42 f6873f fdc64f ffe9aa 2f3758 3d5191 398495 63ceb0 f7caa4".split())
category="structure"


def swing():
    for s in [-1,1]:
        box(1.462*s,0,.091,.332,1.491,.182,17)
        for t in [-1,1]:
            rod((1.462*s,.671*t,.124),(1.462*s,0,3.578),.097,19,8)
        rod((.687*s,0,3.546),(.687*s,-.183,1.949),.032,22,6)
        pot(1.462*s,0,3.527,[(0,.107),(.186,.161),(.306,.046)],21,8)
    rod((-1.601,0,3.533),(1.601,0,3.533),.103,17,8)
    rod((-.798,-.183,1.949),(.798,-.183,1.949),.067,21,8)


def podium():
    pot(0,0,0,[(0,.647),(.081,.657),(.682,.471),(.737,.547),(.801,.517)],24,12)
    for i in range(12):
        a=i*pi/6
        loft([[((r+d)*cos(b),(r+d)*sin(b),z) for b,r,z in [(a,.658,.082),(a+pi/6,.658,.082),(a+pi/12,.47,.687)]] for d in [0,.021]],21 if i%2 else 22)
    pot(0,0,.783,[(0,.523),(.102,.493)],19,12)


def barrel():
    rod((-.592,0,.459),(.592,0,.459),.446/cos(pi/12),19,12)
    for x in [-.481,-.064,.361]:
        rod((x,0,.459),(x+.119,0,.459),.459/cos(pi/12),21,12)
    for s in [-1,1]:
        rod((s*.581,0,.459),(s*.624,0,.459),.393,24,12)
        rod((s*.619,0,.459),(s*.651,0,.459),.173,22,8)


def clubs():
    box(0,0,.079,1.248,.553,.158,17)
    for s in [-1,1]:
        box(s*.563,0,.359,.091,.389,.553,24)
    box(0,0,.56,1.137,.229,.079,21)
    for i in range(5):
        x=(i-2)*.206
        pot(x,0,.143,[(0,.061),(.067,.067),(.134,.031),(.494,.042),(.702,.098),(.831,.071),(.899,.031)],(18,25,20,19,26)[i],8)
        pot(x,0,.838,[(0,.101),(.054,.095)],22,8)

def rope():
    for s in [-1,1]:
        x=1.968*s
        box(x,0,.069,.789,.933,.138,23)
        for t in [-1,1]:
            box(x,.304*t,1.238,.1,.132,2.476,25)
        for i in range(7):
            box(x,0,.296+i*.333,.084,.647,.071,21)
        box(x,0,2.446,.798,.852,.134,19)
    rod((-1.934,0,2.473),(1.934,0,2.473),.046,22,8)


def hoop():
    box(0,0,.091,1.521,.731,.182,24)
    for s in [-1,1]:
        rod((s*.633,0,.174),(0,0,.854),.079,21,6)
    for i in range(24):
        def edge(t):
            a=pi*t/12
            return (1.038*cos(a),0,1.867+1.038*sin(a))
        rod(edge(i),edge(i+1),.094,19 if i%2 else 22,8)


items={
    swing:("Flying bar","trapeze frame",None,(-2.794,1.57,0,0)),
    podium:("Harlequin block","circus podium",(1.105,.884,1.107),(1.43,-.97,0,0)),
    barrel:("Balance roller","rolling barrel",(1.178,.864,.791),(-1.329,-1.126,0,0)),
    clubs:("Five pins","juggling clubs",(1.181,.936,.44),(-3.416,-1.059,0,0)),
    rope:("High line","tightrope towers",None,(3.039,1.59,0,0)),
    hoop:("Tumbling ring","striped hoop",None,(3.626,-.978,0,0)),
}
proxies={"swing":[proxy(1.462*s,1.691,0,.228,3.382,.816) for s in [-1,1]],
         "rope":[proxy(1.968*s,1.255,0,.789,2.51,.839) for s in [-1,1]],
         "hoop":[proxy(0,.406,0,1.231,.812,.422)]}
route=[(0,2.567),(0,-2.511)]
