"""Hazel Coppice and Understory. Stool, shoots, catkins and bank."""
from math import pi,cos,sin
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
palette.extend("372c36 573c31 7e5236 b87640 e8b467 f5d596 26433c 375637 526e32 789437 aeb942 b47724 893f28 563f46 877366 9e8057".split())
theme=["woodland","hazel","rural"]

title="Hazel Coppice and Understory"
category="vegetation"


def crown(x,y,z,r,c):
    pot(x,y,z,[(0,.311*r),(.685*r,r),(1.479*r,.287*r)],c,5)


def stool():
    pot(0,0,0,[(0,.617),(.196,.521),(.291,.387)],17,8)
    for j in range(7):
        a=j*2*pi/7
        x,y=.38*cos(a),.38*sin(a)
        h=.181+.058*(j%3)
        pot(x,y,.118,[(0,.148),(h,.102)],18+j%2,5)
        pot(x,y,.114+h,[(0,.093),(.018,.091)],21,5)


def shoots():
    pot(0,0,0,[(0,.461),(.187,.297)],18,7)
    for j in range(6):
        a=j*pi/3
        x,y=.76*cos(a),.76*sin(a)
        z=.728+.194*(j%3)
        rod((x*.214,y*.214,.119),(x,y,z+.233),.044,19)
        crown(x,y,z,.354+j%2*.095,24+j%3)


def hazel():
    pot(0,0,0,[(0,.521),(.631,.312),(1.331,.183)],17,6)
    for j in range(4):
        a=j*pi/2+.35
        x,y=1.26*cos(a),1.26*sin(a)
        z=1.72+.514*(j%2)
        rod((0,0,.723),(x,y,z+.492),.126,18)
        crown(x,y,z,1.16+.129*(j%2),23+j%3)
        pot(x,y,z-.307,[(0,.054),(.189,.117),(.386,.047)],27,4)
    crown(0,0,2.379,1.463,25)


def arch():
    for s in (-1,1):
        pot(1.305*s,0,0,[(0,.275),(.362,.173)],17,6)
        rod((1.305*s,0,.211),(1.208*s,0,2.569),.134,18)
        rod((1.208*s,0,2.492),(0,0,2.863),.12,18)
        crown(1.233*s,0,2.115,.844,24 if s==1 else 23)
        crown(.637*s,0,2.526,.778,25)
    rod((0,-.174,2.844),(0,.174,2.844),.157,19,6)


def fern():
    pot(0,0,0,[(0,.153),(.122,.098)],22,6)
    for j in range(8):
        a=j*pi/4
        def coord(t,u,v):
            return (t*cos(a)-u*sin(a),t*sin(a)+u*cos(a),v)
        z=.338+.105*(j%3)
        for tri in [[(.018,0,.063),(.36,-.109,z),(.36,.109,z)],[(.36,-.109,z),(.714,0,z-.086),(.36,.109,z)]]:
            loft([[coord(t,u,h+offset) for t,u,h in tri] for offset in (0,.026)],23+j%4)
        rod(coord(.026,0,.068),coord(.371,0,z+.026),.015,26)


def bank():
    for z,w,d,c in [(0,.493,.358,18),(.352,.379,.111,23)]:
        loft([[(x,y,h) for y,h in [(-w,z),(w,z),(w-.122,z+d),(.122-w,z+d)]] for x in (-1,1)],c)
    for j in range(6):
        x=(j-2.5)*.302
        pot(x,-.349,.157,[(0,.123),(.137,.156),(.207,.079)],30+j%2,5)
        pot(x,.036,.423,[(0,.109),(.207+.071*(j%3),.028)],24+j%3,4)


items={
    stool:("Cut stool","sawn stubs",(.781,.281,.781),(-2.341,-1.926,0,0)),
    shoots:("Hazel regrowth","young shoots",(.627,.517,.627),(2.594,-2.192,0,0)),
    hazel:("Fruiting hazel","nuts canopy",(.668,1.361,.668),(-3.634,2.42,0,0)),
    arch:("Coppice arch","lashed boughs",None,(0,1.915,0,0)),
    fern:("Shield fern","radiating fronds",None,(1.224,-.833,0,0)),
    bank:("Coppice bank","earthen boundary",(2,.437,.821),[(x,1.914,0,0) for x in (2.706,4.706)]),
}
proxies={"arch":[proxy(1.266*s,1.233,0,.367,2.466,.391) for s in (-1,1)]+[proxy(0,2.676,0,2.498,.364,.328)]}
route_height=.942
route=[(0,3.11),(0,-3.926)]
