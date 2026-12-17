"""Knotcourt. Two metre inlay modules."""
title="Knotcourt   /   Tessera yard"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("33232b 573134 824137 a45b3b ca854c e2af74 593542 8b524c b27a61 d4a67d f0dba7 134751 157276 55b697 d85236".split())
category="structure"
theme=["medieval","fantasy"]

category="structure"


def slab():
    box(0,0,.083,2,2,.166,23)
    box(0,0,.177,2,2,.022,25)


def rosette():
    slab()
    pot(0,0,.187,[(0,.901),(.011,.901)],27,16)
    for i in range(12):
        a=i*pi/6
        loft([[(u*cos(a)-v*sin(a),u*sin(a)+v*cos(a),z)
               for u,v in [(.179,0),(.568,-.121),(.854,0),(.568,.121)]]
              for z in [.196,.205]],26 if i%2 else 29)
    pot(0,0,.198,[(0,.24),(.01,.24)],30,12)
    pot(0,0,.207,[(0,.119),(.004,.119)],26,8)


def mosaic(corner):
    slab()
    for i in range(10):
        for j in range(10):
            if corner and 2<=i<=5 and 2<=j<=5:continue
            d=abs(j-4.5)
            if corner:
                d=abs(max(i,j)-4.5)
            if d==4.5:c=26
            elif d==3.5:c=27
            elif d==2.5:c=30
            elif d==1.5:c=28
            else:c=26
            if not corner and (i in [2,7] and d==1.5 or i in [1,3,6,8] and d==.5):c=30
            if not corner and i in [2,7] and d==.5:c=27
            box((i-4.5)*.2,(j-4.5)*.2,.195,.197,.197,.014,c)


def turn():
    mosaic(True)
    box(-.2,-.2,.194,.797,.797,.012,27)
    pot(-.2,-.2,.199,[(0,.377),(.006,.377)],30,8)
    pot(-.2,-.2,.204,[(0,.277),(.005,.277)],26,8)
    for j in range(4):
        a=j*pi/2
        pot(-.2+.146*cos(a),-.2+.146*sin(a),.208,[(0,.099),(.004,.099)],28,4)


def border():
    mosaic(False)


def plain():
    slab()
    for i in range(4):
        for j in range(4):
            box((i-1.5)*.5,(j-1.5)*.5,.195,.494,.494,.014,25+(i+j)%2)


def basin():
    pot(0,0,0,[(0,.621),(.124,.62),(.238,.339),(.88,.264),(.913,.567),(1.161,.661)],24,12)
    for j in range(16):
        a=j*pi/8
        rod((.606*cos(a),.606*sin(a),1.034),(.637*cos(a),.637*sin(a),1.049),.091,26 if j%2 else 28,4)
    pot(0,0,1.157,[(0,.55),(.013,.55)],29,12)
    pot(0,0,1.166,[(0,.074),(.083,.055)],21,8)


def seat():
    for x in [-.743,.743]:box(x,0,.24,.292,.677,.48,24)
    box(0,0,.484,2.036,.729,.136,25)
    for i in range(16):
        for j in range(5):
            c=28 if j in [0,4] else (30 if i%4==2 else 26)
            box((i-7.5)*.124,(j-2)*.137,.563,.121,.134,.022,c)


items={
    rosette:("Rosette","radial petals",(2,.211,2),(0,0,0,0)),
    turn:("Border corner","turned bands",(2,.202,2),[(4,4,0,0),(-4,4,0,90),(-4,-4,0,180),(4,-4,0,-90)]),
    border:("Knot border","linked diamonds",(2,.202,2),[(x,y,0,0) for y in [-4,4] for x in [-2,0,2]]+[(x,y,0,90) for x in [-4,4] for y in [-2,0,2]]),
    plain:("Court surround","cream blocks",(2,.202,2),[(x,y,0,0) for x in [-2,0,2] for y in [-2,0,2] if x or y]),
    seat:("Inlaid seat","tessera bands",(1.982,.571,.677),(-2.121,1.998,.202,0)),
    basin:("Drinking basin","ceramic rim",(1.006,1.149,1.021),(2.183,1.822,.202,0)),
}
route=[(0,4.6),(0,-4.6)]
route_height=1.136
