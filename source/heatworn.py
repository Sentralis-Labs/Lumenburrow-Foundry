"""Heatworn. Geothermal dungeon machinery."""
title="Heatworn   /   Thermal plant"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["dungeon","cave"]
palette.extend("191829 2c293d 493546 73505b 9c3d39 de5430 ff8c27 ffd749 fff6a5 574478 795995 beb6ad".split())


def rock(x,y,z,r,h,c):
    pot(x,y,z,[(0,r*.894),(.253*h,r),(.824*h,r*.792),(h,r*.527)],c,7)


bore=.192
level=.906


def exchanger():
    pot(0,0,0,[(0,.894),(.186,.938),(.294,.817)],17,10)
    pot(0,0,.273,[(0,.606),(.931,.621)],20,10)
    for i in range(10):
        a=i*pi/5
        pot(.703*cos(a),.703*sin(a),.256,[(0,.094),(.931,.077)],27,6)
    for i in range(5):
        pot(0,0,.348+.153*i,[(0,.673),(.053,.673)],22,10)
    pot(0,0,1.183,[(0,.838),(.132,.796),(.373,.419)],18,10)
    rod((.517,0,level),(1.302,0,level),bore,27,10)
    rod((1.21,0,level),(1.302,0,level),.269,17,10)


def elbow():
    rod((-.832,0,level),(0,0,level),bore,27,10)
    rod((0,.025,level),(0,-.832,level),bore,27,10)
    pot(0,0,0,[(0,.416),(.198,.417),(.311,.251),(1.014,.247),(1.161,.086)],18,10)
    for i in range(4):
        a=-.832+.167*i
        c=17 if i==0 else 19
        rod((a,0,level),(a+.084,0,level),.269,c,10)
        rod((0,a,level),(0,a+.084,level),.269,c,10)


def cooler():
    box(0,0,.211,1.616,1.449,.422,17)
    box(0,0,.866,1.211,1.144,.985,16)
    for i in range(6):
        box(0,0,.479+.166*i,1.442,1.366,.081,25+i%2)
    box(0,0,1.417,1.551,1.465,.147,17)
    for i in range(5):
        x=(i-2)*.24
        pot(x,0,1.462,[(0,.11),(.32+.171*cos(i*2),.137),(.473+.161*cos(i*2),.019)],26,5)
    rod((0,.507,level),(0,1.087,level),bore,27,10)
    rod((0,.981,level),(0,1.087,level),.269,17,10)


def shutter():
    box(0,0,.132,1.844,1.618,.264,16)
    box(0,0,.261,1.614,1.344,.071,21)
    for j in range(8):
        x=(j-3.5)*.197
        loft([[(x+a,y,z) for a,z in [(-.128,.331),(.082,.487),(.128,.413),(-.086,.27)]] for y in [-.667,.667]],18)
    for s in [-1,1]:
        box(0,.699*s,.337,1.831,.133,.148,17)
        for i in range(5):
            pot((i-2)*.371,.699*s,.398,[(0,.051),(.048,.051)],27,6)


def gauge():
    box(0,0,.112,1.781,.651,.224,16)
    for i in range(3):
        x=(i-1)*.576
        h=1.162+.446*(i==1)
        pot(x,0,.191,[(0,.111),(h-.203,.096)],18)
        rod((x,-.166,h),(x,.166,h),.316,17,9)
        rod((x,-.183,h),(x,-.134,h),.259,24,9)
        a=pi*(.244+.237*i)
        rod((x,-.219,h),(x+.211*cos(a),-.219,h+.211*sin(a)),.031,20)
        rod((x,-.231,h),(x,-.166,h),.034,16,6)


def wheel():
    box(0,0,.156,2.176,.986,.312,16)
    for s in [-1,1]:
        rod((s*.796,.217,.194),(0,.217,1.483),.137,18,7)
    for i in range(12):
        a,b=i*pi/6,(i+1)*pi/6
        rod((.83*cos(a),0,1.463+.83*sin(a)),(.83*cos(b),0,1.463+.83*sin(b)),.137,17,6)
        rod((.802*cos(a),0,1.463+.802*sin(a)),(1.068*cos(a+.148),0,1.463+1.068*sin(a+.148)),.122,19,7)
        if i%2==0:
            rod((0,0,1.463),(.79*cos(a),0,1.463+.79*sin(a)),.078,27,6)
    rod((0,-.351,1.463),(0,.398,1.463),.22,22,10)
    for j in range(8):
        x=1.023
        z=.351+j*.183
        for s in [-1,1]:
            rod((x,-.132,z),(x+.078*s,-.132,z+.092),.026,27)
            rod((x,-.132,z+.184),(x+.078*s,-.132,z+.092),.026,27)


items={
    exchanger:("Hot dais","heat exchange",(1.542,1.433,1.546),(-3.48,1.423,0,0)),
    elbow:("Pipe bend","insulated return",(.672,1.083,.677),(-1.346,1.423,0,0)),
    cooler:("Stone cooler","chiller",(1.531,1.634,1.463),(-1.346,-.496,0,0)),
    shutter:("Vent shutter","thermal grille",(1.822,.441,1.614),(1.755,-.839,0,0)),
    gauge:("Heat meters","gauge cluster",(1.696,1.362,.469),(-3.328,-1.037,0,0)),
    wheel:("Steam rotor","chain drive",(2.089,2.375,.724),(1.895,1.591,0,0)),
}
route=[(0,2.54),(0,-2.541)]
