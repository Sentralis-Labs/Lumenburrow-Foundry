"""Briarjaw. An overgrown trap garden."""
title="Briarjaw   /   Amber bog"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("292136 452636 7e2c44 a53f4e d5575b f59676 ffc150 ffe9a1 1b403b 315645 528040 8eb040 c5da5b 9961a5 e3a2cb".split())
theme=["nature","fantasy"]
category="structure"


def teeth():
    pot(0,0,0,[(0,.716),(.192,.493),(.75,.147),(1.137,.273)],25,8)
    for s in [-1,1]:
        loft([[(s*(u+.134*v),v,1.036+u*.749+h) for u,v in [(0,-.47),(.62,-.848),(1.297,-.423),(1.297,.431),(.576,.873),(0,.463)][::s]]
              for h in [0,.24]],26)
        loft([[(s*(u+.134*v),v,1.268+u*.749+h) for u,v in [(.06,-.389),(.589,-.785),(1.201,-.398),(1.201,.383),(.58,.793),(.06,.385)][::s]]
              for h in [0,.063]],19)
        for j in range(6):
            y=(j-2.5)*.157
            loft([[(s*(x+.134*y)+r*cos(a*pi/3),y+r*sin(a*pi/3),z) for a in range(6)]
                  for x,z,r in [(1.243,2.177,.086),(.984,2.741,.012)]],23)
        for t in [-1,1]:
            for i in range(3):
                x=.285+.243*i
                y=t*(.49+.371*i/2)
                rod((s*x,y*.95,1.194+x*.749),(s*x*.82,y*.734,1.717+x*.749),.064,28,5)


def arch():
    for s in [-1,1]:
        pot(s*1.826,0,0,[(0,.482),(.192,.437),(.551,.227)],24,8)
        path=[(s*1.826,0,.354),(s*1.491,.054,1.651),(s*1.561,0,2.404),(s*.965,0,3.063),(0,0,3.267)]
        for a,b in zip(path,path[1:]):rod(a,b,.251,25,7)
        for i in range(4):
            x=s*(.184+i*.357)
            z=3.22-.352*(i/3)**2
            h=2.391+.29*(i%2)-i*.037
            rod((x,0,z),(x,-.068,h),.047,26,6)
            pot(x,-.068,h-.179,[(0,.066),(.099,.151),(.259,.041)],21,7)


def pod():
    pot(0,0,0,[(0,.254),(.428,.489),(.943,.241),(1.15,.057)],22,8)
    for j in range(7):
        a=j*pi*2/7
        rod((0,0,.143),(.526*cos(a),.526*sin(a),.503),.121,25+j%2,6)
        rod((.526*cos(a),.526*sin(a),.503),(.417*cos(a),.417*sin(a),.961),.073,27,6)


def lamp():
    pot(0,0,0,[(0,.346),(.258,.168),(.964,.116)],25,7)
    for j in range(3):
        a=j*2*pi/3
        u,v=.639*cos(a),.639*sin(a)
        h=1.48+.316*j
        rod((0,0,.826),(u*.47,v*.47,h+.25),.098,26,7)
        rod((u*.47,v*.47,h+.25),(u,v,h),.071,25,7)
        pot(u,v,h-.607,[(0,.074),(.231,.244),(.486,.182),(.619,.043)],22,8)
        pot(u,v,h-.603,[(0,.124),(.1,.189)],19,8)


def bridge():
    box(0,0,.126,2.647,4,.252,24)
    for s in [-1,1]:box(s*1.814,0,.181,1.044,1.128,.362,25)
    for i in range(16):
        y=.25*(i-7.5)
        box(0,y,.307,2.576,.25,.11,18+i%2)
        for s in [-1,1]:
            x=s*1.154
            z=.831+.247*cos(y*3.14)
            rod((x,y,.251),(s*1.263,y,z),.115,26,6)
            if i%2:
                rod((s*1.263,y,z-.071),(s*1.024,y,z+.332),.092,23,6)


def thorns():
    for x in [-1,0,1]:
        pot(x,0,0,[(0,.312),(.336,.149),(.49,.153)],25,6)
    for j in range(2):
        for i in range(8):
            x=(i-4)*.311
            z=.707+(-1)**(i+j)*.249
            rod((x,0,z),(x+.311,0,1.414-z),.129,24+j*2,6)
            if z>.71:
                rod((x,0,z),(x+.143,-.131,1.366),.079,21,5)


items={
    teeth:("Snap maw","toothed trap",(1.441,1.36,.983),(-3.962,2.074,0,0)),
    arch:("Resin arch","sticky drops",None,(0,2,.362,0)),
    pod:("Bait pod","amber heart",(.826,.821,.849),(3.614,2.172,0,0)),
    lamp:("Lure cluster","three bells",(.42,1.321,.42),(-3.967,-2.018,0,0)),
    bridge:("Throat bridge","raised ribs",None,[(0,y,0,0) for y in [-2,2]]),
    thorns:("Broken hedge","vine spikes",(2.394,1.014,.327),(3.747,-2.17,0,0)),
}
proxies={
    "bridge":[proxy(0,.181,0,2.647,.362,4)]+[proxy(x,.701,0,.242,.678,4) for x in [-1.177,1.177]],
    "arch":[proxy(x,1.381,0,.642,2.762,.484) for x in [-1.572,1.572]]+[proxy(0,2.825,0,2.677,1.117,.422)],
}
route=[(0,3.75),(0,-3.75)]
route_height=1.281
