"""Propbank. Tidal restoration nursery."""
title="Propbank   /   Tidal restoration"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["modern","urban"]
palette.extend("131629 252940 42435b 758498 bdccd3 fdeed2 f8a52d e35248 9e3d71 623896 33d0b0 10667b".split())


def brace(x,y,z,w,d,h):
    for s in [-1,1]:
        for t in [-1,1]:
            box(x+s*w/2,y+t*d/2,z,.042,.042,h,19)


def nursery():
    box(0,0,.117,1.204,.897,.234,27)
    for i in range(4):
        for j in range(3):
            x=(i-1.5)*.289
            y=(j-1)*.289
            pot(x,y,.187,[(0,.103),(.139,.133)],17,7)
            pot(x,y,.317,[(0,.107),(.024,.107)],18,7)
            if (i+j)%3:
                z=.489+.031*(i+j)
                rod((x,y,.336),(x+.051,y,z),.022,14)
                for s in [-1,1]:
                    rod((x+.044,y,z-.022),(x+.066+s*.077,y,z+.082),.042,13,5)


def guard():
    for j in range(3):
        z=.042+j*.593
        for i in range(10):
            a,b=pi*i/5,pi*(i+1)/5
            rod((.399*cos(a),.399*sin(a),z),(.399*cos(b),.399*sin(b),z),.032,27)
    for i in range(10):
        x,y=.399*cos(pi*i/5),.399*sin(pi*i/5)
        pot(x,y,0,[(0,.023),(1.264,.023)],18,5)
        if i%2==0:
            pot(x,y,1.155,[(0,.032),(.196,.032)],22,5)


def gauge():
    pot(0,0,0,[(0,.171),(.276,.164),(.361,.061),(2.063,.053)],18,8)
    box(0,-.082,1.186,.297,.056,1.673,20)
    for i in range(20):
        box(-.054,-.122,.414+i*.079,.073+.111*(i%5==0),.032,.023,16)
    pot(0,0,.611,[(0,.226),(.137,.226)],23,9)
    pot(0,0,2.051,[(0,.12),(.287,.124)],22,6)


def clock():
    box(0,0,.092,.816,.666,.184,17)
    box(0,0,.794,.171,.161,1.521,18)
    for r,c,y in [(.589,27,-.146),(.518,20,-.181)]:
        rod((0,y,1.688),(0,.032,1.688),r,c,12)
    for j in range(12):
        a=pi*j/6
        rod((.401*cos(a),-.189,1.688+.401*sin(a)),(.473*cos(a),-.189,1.688+.473*sin(a)),.026,17)
    for s in [-1,1]:
        for i in range(3):
            box((i-1)*.079,-.192,1.688+.261*s+.039*(i%2),.082,.031,.044,27 if s<0 else 22)
    rod((0,-.229,1.688),(.309,-.229,1.896),.031,23)
    rod((0,-.251,1.688),(0,-.171,1.688),.069,17,8)


def pontoon():
    for s in [-1,1]:
        rod((s*.81,-1.184,.235),(s*.81,1.184,.235),.235/cos(pi/12),27,12)
        for y in [-.883,0,.883]:
            rod((s*.81,y-.046,.247),(s*.81,y+.046,.247),.247/cos(pi/12),17,12)
    box(0,0,.473,2.314,2.4,.087,18)
    for j in range(10):
        box(0,-1.08+j*.24,.551,2.4,.233,.078,20-j%2)
    for s in [-1,1]:
        for t in [-1,1]:
            box(1.082*s,.861*t,.647,.099,.222,.131,22)


def seeds():
    pot(0,0,0,[(0,.252),(.431,.388)],27,11)
    for z in [.097,.286,.399]:
        pot(0,0,z,[(0,.273+.32*z),(.038,.292+.32*z)],26,11)
    for j in range(9):
        x,y=.199*cos(j*2.399),.199*sin(j*2.399)
        z=.654+.068*(j%3)
        rod((x*.46,y*.46,.371),(x*1.411,y*1.411,z),.039,14,6)
        pot(1.411*x,1.411*y,z-.049,[(0,.061),(.091,.063),(.142,.022)],13,5)
    for i in range(10):
        a,b=pi*i/10,pi*(i+1)/10
        rod((.384*cos(a),0,.411+.621*sin(a)),(.384*cos(b),0,.411+.621*sin(b)),.033,22,6)


items={
    nursery:("Seedling trays","restoration stock",(1.131,.321,.824),(-2.453,-.159,0,0)),
    guard:("Root exclosure","protective cage",(.722,1.231,.711),(-2.717,1.813,0,0)),
    gauge:("Mud gauge","sediment level",(.252,2.331,.237),(2.89,1.893,0,0)),
    clock:("Tide dial","high low water",(.567,2.078,.31),(2.148,-1.319,0,0)),
    pontoon:("Nursery float","floating platform",(2.4,.59,2.4),[(0,-1.2,0,0),(0,1.2,0,0)]),
    seeds:("Seed basket","propagules",None,(-1.947,-1.853,0,0)),
}
route_height=1.51
route=[(0,2.263),(0,-2.252)]
