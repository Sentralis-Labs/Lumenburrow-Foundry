from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("172229 2b363d 475863 637681 8d9d9b bbc4b7 14342b 205746 33805b 69a05b 78523a a6734f cda477 b24b28 ef6628 ffab46".split())
category="structure"
theme=["voxel","expedition","crossing"]


title="Voxel Cable Crossings and Ropeways"


def v(x,y,z,w,d,h,c):
    box((x+w/2)/8,(y+d/2)/8,(z+h/2)/8,w/8,d/8,h/8,c)


def deck():
    v(-12,-8,0,24,16,1,17)
    for i in range(12):
        v(-12+2*i,-8,1,2,16,1,27 if i%2 else 26)


def entry():
    deck()
    for y in (-9,7):
        v(-1,y,0,2,2,22,23)
        for z in (5,16):
            v(-1,y-1,z,2,4,2,30)
    v(-2,-10,22,4,20,2,18)
    for x in (-2,1):
        v(x,-1,21,1,2,1,30)


def sag():
    deck()
    for y in (-8,7):
        for x in (-12,11):
            v(x,y,2,1,1,9,23)
        for i in range(6):
            h=9+abs(2*i-5)//2
            v(-12+i*4,y,h,4,1,2,28)
            v(-11+i*4,y,2,1,1,h-2,18)


def net():
    deck()
    for y in (-8,7):
        for x in range(-12,12,3):
            v(x,y,2,1,1,9,23)
        for z in (4,7,10):
            v(-12,y+(1 if y<0 else -1),z,24,1,1,27)
        v(-12,y,11,24,1,1,30)


def anchor():
    deck()
    for y in (-10,6):
        for i in range(4):
            v(-6+i,y,2+i*2,12-i*2,4,2,18+i)
        v(-12,-8 if y<0 else 7,11,24,1,1,30)
        v(-1,y,10,2,4,2,23)


def drive():
    deck()
    for x in (-7,5):
        v(x,6,2,2,3,12,18)
        v(x,6,11,2,3,2,30)
    v(-8,7,6,16,2,4,20)
    for x in (-5,3):
        v(x,6,5,2,4,6,23)
    v(-12,9,8,24,1,1,17)
    v(-4,-9,2,8,3,6,22)
    v(-3,-9,8,6,3,1,30)


def canopy():
    deck()
    for y in (-8,6):
        for x in (-10,8):
            v(x,y,2,2,2,19,26)
        v(-11,y,20,22,2,2,18)
    for i in range(4):
        for y in (-8+2*i,6-2*i):
            v(-10,y,22+i,20,2,1,23+i%2)
    v(-10,-1,26,20,2,1,30)


def chair():
    deck()
    for y in (-8,6):
        v(-1,y,2,2,2,24,18)
    v(-2,-8,25,4,16,2,17)
    v(-12,-1,25,24,2,1,20)
    v(-2,-2,22,4,4,3,30)
    v(-2,2,12,4,2,11,23)
    v(-5,-4,11,10,8,2,23)
    v(-5,2,13,10,2,5,30)


def span():
    deck()
    for y in (-8,6):
        v(-12,y,2,24,2,2,18)
        for x in (-10,-4,2,8):
            v(x,y,4,2,2,7,20)
        v(-12,y,11,24,2,1,30)



items={
    entry:("Ropeway entrance","pylon",None,(-4.5,1.5,0,0)),
    drive:("Cable drive platform","drum",None,(-1.5,1.5,0,0)),
    canopy:("Covered crossing","canopy",None,(1.5,1.5,0,0)),
    chair:("Suspended cargo seat","hoist",None,(4.5,1.5,0,0)),
    anchor:("Anchor blocks","tension",None,(-4.5,-1.5,0,0)),
    sag:("Suspension footbridge","rope",None,(-1.5,-1.5,0,0)),
    net:("Net guard bridge","mesh",None,(1.5,-1.5,0,0)),
    span:("Cable support span","rails",None,(4.5,-1.5,0,0)),
}
proxies={}
for fn in items:
    p=proxies[fn.__name__]=[proxy(0,.125,0,3,.25,2)]
    for s in (-1,1):
        w,h={entry:(.25,2.5),sag:(3,1.125),net:(3,1.375),anchor:(3,1),drive:(2,1.25),
             canopy:(2.5,2.375),chair:(.25,2.875),span:(3,1.25)}[fn]
        p.append(proxy(0,.25+h/2,.875*s,w,h,.25))
    if fn in (canopy,entry,chair):
        p.append(proxy(0,2.8125 if fn!=chair else 3.25,0,2.5 if fn==canopy else .5,.125,2))
    if fn==chair:
        p.append(proxy(0,2.1875,0,1.25,1.625,1))
route=[(-5.875,1.5),(5.875,1.5)]
route_height=1.1875
