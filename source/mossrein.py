"""Mossrein. Giant snail camp."""
title="Mossrein   /   Moss merchants"
from source.mesh import box,rod,pot,palette,loft
from math import pi,sin,cos
palette.extend("262139 442c3a 733740 9d5041 cd7541 e8ad5c ffde8c 1f4851 2b7774 65a478 a9bd6c e4da82 823b63 b05d6b ec976e".split())
theme=["fantasy","woodland"]


def spiral(x,y,z,r,c):
    def p(j):
        a=j*.562
        w=r*(.054+.044*j)
        return x+w*cos(a),y,z+w*sin(a)
    for j in range(19):rod(p(j),p(j+1),r*(.029+j*.002),c,3)

from source.collision import box as proxy
category="structure"


def shelter():
    for s in [-1,1]:
        box(s*1.656,0,.662,.257,3.691,1.324,17)
        for y in [-1.738,0,1.738]:
            box(s*1.665,y,.707,.299,.176,1.414,20)
    for j in range(12):
        a=j*pi/12
        loft([[(r*cos(t),y,1.306+r*sin(t)) for r,t in [(1.524,a),(1.524,a+pi/12),(1.799,a+pi/12),(1.799,a)]]
              for y in [-1.896,1.896]],18+j%3)
    box(0,1.794,.699,3.166,.121,1.398,17)
    loft([[(1.531*cos(i*pi/12),y,1.313+1.531*sin(i*pi/12)) for i in range(12,-1,-1)] for y in [1.741,1.877]],19)
    spiral(0,1.724,1.382,1.408,22)
    for y in (-1.935,1.935):
        for j in range(12):
            a=j*pi/12
            rod((1.652*cos(a),y,1.306+1.652*sin(a)),(1.652*cos(a+pi/12),y,1.306+1.652*sin(a+pi/12)),.126,21,6)


def steps():
    for i in range(8):
        h=.2*(i+1)
        box(0,(i-3.5)*.288,h/2,1.166,.288,h,17)
        box(0,(i-3.5)*.288,h-.027,1.208,.287,.056,19+i%2)
    for y,z in [(-.991,.978),(.991,2.378)]:
        box(-.563,y,z-.382,.087,.093,.794,17)
    rod((-.563,-1.076,.934),(-.563,1.076,2.446),.057,21,6)


def harness():
    for x in [-.759,.759]:
        box(x,0,.077,.164,.89,.154,17)
        box(x,0,.849,.092,.113,1.579,19)
    box(0,0,1.549,1.823,.154,.117,17)
    for x,r,c in [(-.379,.245,21),(.292,.316,28)]:
        box(x,-.09,1.555,.072,.167,.095,22)
        for j in range(12):
            a=j*pi/6
            def p(t):
                return x+r*cos(t),-.116,1.034+.559*sin(t)
            rod(p(a),p(a+pi/6),.047,c)
        box(x,-.133,.573,.277,.091,.157,22)
        box(x,-.181,.573,.141,.022,.067,17)


def trough():
    for x in [-.615,.615]:
        pot(x,0,0,[(0,.259),(.364,.194)],17,7)
    loft([[(w*cos(i*pi/6),d*sin(i*pi/6),z) for i in range(12)]
          for w,d,z in [(.784,.271,.321),(1.139,.468,.579),(1.128,.445,.611)]],25)
    loft([[(w*cos(i*pi/6),d*sin(i*pi/6),z) for i in range(12)]
          for w,d,z in [(.894,.363,.608),(.95,.384,.621)]],24)
    rod((-1.334,0,.741),(-1.003,0,.569),.064,26)
    for s in [-1,1]:
        rod((s*.999,0,.571),(s*1.151,0,.793),.064,25)


def manger():
    for x in [-.726,.726]:
        for y in [-.331,.331]:
            box(x,y,.379,.106,.105,.758,17)
    box(0,0,.319,1.546,.738,.091,18)
    for s in [-1,1]:
        for j in range(3):
            box(0,s*.327,.391+j*.137,1.563,.067,.101,19+j%2)
    for j in range(7):
        pot((j-3)*.193,.097*(1 if j%2 else -1),.36,[(0,.174),(.331,.23),(.496+j%3*.053,.119)],24+j%3,7)


def stand():
    pot(0,0,0,[(0,.518),(.229,.317),(.789,.156)],17,8)
    box(0,0,.811,1.246,.593,.109,19)
    for x in [-.523,.523]:
        box(x,0,1.098,.106,.578,.534,18)
    rod((0,-.401,1.399),(0,.401,1.399),.526,28,12)
    spiral(0,-.415,1.399,.511,22)
    for x in [-.229,.229]:box(x,0,1.918,.107,.728,.093,21)


items={
    harness:("Harness rack","leather straps",(1.567,1.572,.237),(-4.359,2.321,0,0)),
    shelter:("Shell shelter","spiral shelter",None,(0,2.321,0,0)),
    manger:("Moss manger","feeding rack",(1.549,.758,.713),(4.359,2.321,0,0)),
    steps:("Mounting steps","eight treads",None,(-4.359,-1.877,0,0)),
    trough:("Leaf trough","water cradle",(1.881,.603,.748),(-1.618,-1.877,0,0)),
    stand:("Repair stand","shell clamp",(1.046,1.833,.718),(3.321,-1.877,0,0)),
}
proxies={
    "steps":[proxy(0,.1*(i+1),-(i-3.5)*.288,1.202,.2*(i+1),.288) for i in range(8)],
    "shelter":[proxy(s*1.654,1.083,0,.316,2.166,3.744) for s in [-1,1]]+
              [proxy(0,1.313,-1.794,2.971,2.626,.129),proxy(0,2.703,0,2.95,.567,3.637)],
}
route=[(0,3),(0,-3)]
