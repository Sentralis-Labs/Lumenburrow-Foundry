"""Giltstripe. Travelling big top."""
title="Giltstripe   /   Big top"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("341d42 5e2753 9a2a46 d33c42 f6873f fdc64f ffe9aa 2f3758 3d5191 398495 63ceb0 f7caa4".split())
category="structure"


def canopy():
    for i in range(20):
        def sector(r,z):
            return [(r*cos(j*pi/10),r*sin(j*pi/10),z) for j in [i,i+1]]
        c=19 if i%2 else 22
        for r,h,R,H in [(6.188,3.493,3.218,4.417),(3.218,4.417,.192,6.576)]:
            loft([sector(r,h+d)+sector(R,H+d)[::-1] for d in [0,.113]],c)
        if i not in [14,15]:
            loft([sector(5.967,z)+sector(5.889,z)[::-1] for z in [0,3.562]],c)
        loft([sector(6.202,z)+sector(6.075,z)[::-1] for z in [3.166,3.522]],24)
        x,y=sector(5.92,0)[0][:2]
        if i!=15:
            pot(x,y,0,[(0,.101),(3.552,.101)],17,6)
    pot(0,0,6.531,[(0,.372),(.25,.37),(.693,.142)],21,10)


def curb():
    for i in range(24):
        def ends(j,z):
            return [(r*cos(j*pi/12),r*sin(j*pi/12),z) for r in [2.932,3.251]]
        loft([ends(i,z)+ends(i+1,z)[::-1] for z in [0,.222]],19 if i%2 else 22)
        x,y=3.253*cos((i+.5)*pi/12),3.253*sin((i+.5)*pi/12)
        pot(x*.951,y*.951,.211,[(0,.069),(.063,.063)],21,6)


def wagon():
    for s in [-1,1]:
        for t in [-1,1]:
            x=.933*s
            rod((x,.589*t,.401),(x,.774*t,.401),.401/cos(pi/12),23,12)
            rod((x,.763*t,.401),(x,.811*t,.401),.277,19,10)
            rod((x,.794*t,.401),(x,.844*t,.401),.107,21,8)
        box(1.186*s,0,1.516,.177,1.273,2.082,24)
    box(0,0,.861,2.267,1.229,.828,18)
    box(0,.571,1.714,2.403,.121,1.559,17)
    box(0,-.604,1.294,2.499,.374,.113,21)
    for j in range(9):
        x=(j-4)*.318
        box(x,0,2.534,.318,1.664,.217,19 if j%2 else 22)
        box(x,-.766,2.386,.312,.174,.197,19 if j%2 else 22)
    for i in range(3):
        box((i-1)*.639,-.627,.899,.486,.063,.276,22)
        rod(((i-1)*.639,-.653,.899),((i-1)*.639,-.716,.899),.105,19)


def seats():
    for j in range(3):
        y=(j-1)*.507
        h=.417+.356*j
        box(0,y,h/2,2.412,.496,h,23)
        for i in range(4):
            box((i-1.5)*.582,y,h,.556,.471,.119,18+j%2)

def drum():
    pot(0,0,0,[(0,.461),(.086,.474),(.496,.319),(.588,.45)],17,10)
    rod((0,.261,1.291),(0,-.272,1.291),.776,19,16)
    for s in [-1,1]:
        rod((0,.236*s,1.291),(0,.314*s,1.291),.79,21,16)
        rod((0,.297*s,1.291),(0,.339*s,1.291),.678,22,16)
    for j in range(8):
        a=j*pi/4
        rod((0,-.359,1.291),(.516*cos(a),-.359,1.291+.516*sin(a)),.054,18)
    rod((0,-.34,1.291),(0,-.396,1.291),.211,24,10)


def flags():
    for s in [-1,1]:
        pot(1.618*s,0,0,[(0,.26),(.166,.231),(.231,.057),(2.764,.053),(2.836,.11),(2.966,.028)],21,8)
    for i in range(9):
        def pt(j):
            return ((j-4.5)*.36,0,2.329+.019*(j-4.5)**2)
        rod(pt(i),pt(i+1),.034,16,5)
        loft([[(x,y,z) for x,_,z in [pt(i),pt(i+1)]+[((i-4)*.36,0,1.874+.019*(i-4)**2)]] for y in [-.018,.018]],(19,22,25)[i%3])


items={
    canopy:("Star pavilion","striped tent",None,(0,0,0,0)),
    curb:("Ring curb","arena border",None,(0,0,0,0)),
    wagon:("Box office","ticket wagon",(2.416,2.43,1.223),(-3.659,-6.732,0,0)),
    seats:("Gallery steps","tiered seats",(2.378,1.071,1.472),[(0,4.553,0,0),(-4.512,0,0,90),(4.512,0,0,-90)]),
    drum:("Star drum","entry sign",(.987,1.933,.567),(2.994,-6.418,0,0)),
    flags:("Bunting portal","pennant line",None,(0,-7.764,0,0)),
}
proxies={"canopy":[proxy(5.854*cos((i+.5)*pi/10),1.68,-5.854*sin((i+.5)*pi/10),.336+1.798*abs(sin((i+.5)*pi/10)),3.36,.336+1.798*abs(cos((i+.5)*pi/10))) for i in range(20) if i not in [14,15]],
         "flags":[proxy(1.618*s,1.38,0,.2,2.76,.2) for s in [-1,1]]}
route=[(0,8.675),(0,3.687)]
