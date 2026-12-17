"""Vaultwater. Four metre aqueduct modules with a separate inspection catwalk."""
from math import pi,cos,sin
from source.mesh import box,pot,loft,rod,palette
from source.collision import box as proxy
palette.extend("484053 645761 866e6b a58d7d c5af95 e2cdac 486258 798452 397473 58a6a2".split())
title="Vaultwater   /   Aqueduct"
theme=["fantasy","ruins"]
category="structure"
sides=(-1,1)


def span():
    for s in sides:
        box(s*1.741,0,.837,.518,1.078,1.674,18)
        box(s*1.704,0,.178,.592,1.297,.356,17)
        box(s*1.673,0,1.518,.654,1.222,.179,20)
    for j in range(12):
        def wedge(r,k,y):
            a=k*pi/12
            return r*cos(a),y,1.596+r*sin(a)
        loft([[wedge(r,k,y) for r,k in [(1.459,j),(1.976,j),(1.976,j+1),(1.459,j+1)]]
              for y in (.541,-.541)],18+j%3)
        p,q=[wedge(1.91,k,0) for k in (j+1,j)]
        loft([[(p[0],y,p[2]),(q[0],y,q[2]),(q[0],y,3.677),(p[0],y,3.677)] for y in (.485,-.485)],17)
    for s in sides:
        box(s*1.95,0,2.569,.1,.967,2.062,17)
    box(0,0,3.694,4,1.172,.267,19)
    for s in sides:
        box(0,s*.474,3.944,4,.182,.348,20)
    box(0,0,3.867,4,.796,.128,24)


def pier():
    box(0,0,1.829,1.076,1.541,3.658,17)
    for j in range(8):
        box(0,0,.242+j*.441,1.196,1.628,.418,18+j%2)
    box(0,0,.183,1.378,1.821,.366,16)
    box(0,0,3.677,1.437,1.865,.319,20)
    for s in sides:
        box(0,s*.525,3.944,1.437,.279,.348,18)
    box(0,0,3.867,1.437,.796,.128,24)


def lip():
    box(0,0,.093,1.162,1.241,.186,17)
    for s in sides:
        box(0,s*.478,.269,1.162,.214,.348,19)
    box(0,0,.193,1.162,.796,.128,25)
    box(.503,0,.137,.156,1.308,.274,20)


def ruin():
    for k in range(4):
        x=k*.498-.747
        h=(1.11,1.684,2.478,3.632)[k]
        box(x,0,h/2,.498,1.043,h,17+k%2)
        box(x,0,h,.498,1.154,.124,23)
    box(0,0,.132,2,1.281,.264,16)
    box(.428,0,3.676,1.144,1.172,.24,18)
    box(.118,.396,3.931,.511,.25,.314,19)


def pool():
    pot(0,0,0,[(0,1.097),(.132,1.136),(.327,1.038),(.409,1.107),(.424,.954),(.181,.838)],19,12)
    pot(0,0,.177,[(0,.873),(.118,.901)],24,12)
    for j in range(3):
        pot(-.3+j*.246,.243,.28,[(0,.104),(.033,.101)],25,6)


def walk():
    for s in sides:
        box(0,s*.411,.103,3.79,.136,.206,16)
    for j in range(11):
        box((j-5)*.359,0,.212,.348,1.106,.11,18+j%2)
    for j in range(5):
        box((j-2)*.919,-.492,.695,.084,.092,1.113,17)
    box(0,-.49,1.231,3.954,.108,.107,21)
    box(0,-.49,.809,3.814,.079,.081,20)


items={
    span:("Channel arch","flow aqueduct",None,(0,0,0,0)),
    pier:("Channel pier","support cap",(1.288,3.937,1.694),(2.7185,0,0,0)),
    lip:("Overflow lip","spout chute",(1.15,.397,1.191),(4.018,0,3.674,0)),
    ruin:("Broken span","ruined masonry",(1.967,2.177,1.126),(-3,0,0,0)),
    pool:("Spill basin","round pool",(2.048,.407,2.039),(4.722,0,0,0)),
    walk:("Inspection walk","planks rail",None,(-3.017,-1.613,0,0)),
}
proxies={
    "span":[proxy(s*1.666,1.198,0,.668,2.396,1.176) for s in sides]+[proxy(0,3.243,0,4,1.698,1.126)],
    "walk":[proxy(0,.133,0,3.943,.266,1.087),proxy(0,.778,.489,3.914,1.031,.097)],
}
route=[(.125,2.273),(.125,-2.137)]
