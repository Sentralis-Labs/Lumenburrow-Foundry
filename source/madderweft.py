"""Madderweft. Flat-woven reliefs for interiors."""
title="Madderweft   /   Woven floors"
from source.mesh import box,pot,rod,loft,palette
from math import pi,cos,sin
palette.extend("342139 592935 833339 b34034 d5673e 194052 236375 42938d c59052 edbc6a f4d896 563934 8b4d32 b47542".split())
theme=["medieval","interior"]
category="structure"


def gem(x,y,w,h,z,c):
    loft([[(x+i,y+j,u) for i,j in [(w,0),(0,h),(-w,0),(0,-h)]] for u in [z,z+.004]],c)


def runner():
    box(0,0,.007,.914,3.73,.014,17)
    for s in [-1,1]:
        for j in range(13):
            box((j-6)*.069,s*1.922,.006,.043,.133,.012,26)
        box(.377*s,0,.016,.044,3.731,.004,25)
        box(.32*s,0,.016,.031,3.731,.004,20)
    for j in range(7):
        y=(j-3)*.516
        gem(0,y,.281,.242,.014,19)
        gem(0,y,.141,.179,.018,25)
        gem(0,y,.049,.072,.022,21)


def roundel():
    for j,(r,c) in enumerate([(1,25),(.958,22),(.799,26),(.734,21),(.346,19),(.266,24),(.207,17)]):
        pot(0,0,j*.003,[(0,r),(.003,r)],c,20)
    for i in range(10):
        a=i*pi/5
        gem(.526*cos(a),.526*sin(a),.132,.139,.012,26)
        gem(.874*cos(a),.874*sin(a),.046,.046,.006,19)


def hearth():
    for j,(r,c) in enumerate([(1.126,17),(1.012,25),(.921,19),(.504,24),(.451,16)]):
        loft([[(r*cos(i*pi/16),.494-r*sin(i*pi/16),z) for i in range(16,-1,-1)] for z in [j*.004,(j+1)*.004]],c)
    for j in range(7):
        a=(j+1)*pi/8
        gem(.73*cos(a),.494-.73*sin(a),.131,.132,.012,26)
    box(0,.449,.022,2.174,.082,.014,23)


def seal():
    for j,(r,c) in enumerate([(1.21,19),(1.133,26),(1.046,17),(.77,25),(.659,21),(.431,24)]):
        pot(0,0,j*.003,[(0,r),(.003,r)],c,8)
    for j in range(8):
        a=j*pi/4
        gem(.884*cos(a),.884*sin(a),.107,.102,.009,26)
    gem(0,0,.354,.354,.018,18)
    gem(0,0,.183,.181,.022,25)


def angled():
    for j,(w,c) in enumerate([(.607,21),(.528,23),(.451,25),(.378,22)]):
        for s in [-1,1]:
            a=[(x*s,y) for x,y in [(0,-w-.33),(1.42,-w+.341),(1.42,w+.341),(0,w-.33)]][::s]
            loft([[(x,y,z) for x,y in a] for z in [j*.005,(j+1)*.005]],c)
    for i in range(-4,5):
        gem(i*.311,-.329+abs(i)*.148,.124,.187,.02,26)
    for s in [-1,1]:
        for j in range(11):
            box(1.471*s,.342+(j-5)*.105,.005,.118,.065,.01,24)


def split():
    box(0,.716,.007,1.969,.578,.014,18)
    for s in [-1,1]:
        x=.526*s
        box(x,-.322,.007,.917,1.498,.014,18)
        box(x,-.211,.016,.761,1.452,.004,25)
        box(x,-.211,.02,.62,1.35,.004,17)
        for j in range(3):
            gem(x,-.656+j*.446,.212,.174,.022,20+j)
    for j in range(7):
        gem((j-3)*.272,.748,.103,.164,.014,26)


items={
    runner:("Landing runner","stair threshold",None,(-3.55,0,0,0)),
    roundel:("Pearl circle","round mat",None,(-1.339,1.552,0,0)),
    hearth:("Hearth fan","half moon",None,(1.303,1.576,0,0)),
    seal:("Octagon seal","medallion",None,(-1.385,-1.292,0,0)),
    angled:("Chevron turn","angled hall",None,(1.794,-1.482,0,0)),
    split:("Double tongue","door rug",None,(3.849,1.551,0,0)),
}
route=[(-4,.13),(4,.13)]
