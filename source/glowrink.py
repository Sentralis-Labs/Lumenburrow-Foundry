"""Retro Roller Disco. Two metre modules with a common level skating surface."""
from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
theme=["retro","roller","disco"]
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
from source.collision import box as proxy
from itertools import groupby
title="Retro Roller Disco"
category="structure"


def floor(pixels):
    box(0,0,.04,2,2,.08,16)
    # Cut continuous inlays instead of placing one block per pixel.
    for j,row in enumerate(pixels):
        x=-1
        for v,run in groupby(row):
            width=.25*len(list(run))
            box(x+width/2,.875-j*.25,.1,width,.25,.04,{"*":24,"+":29,".":17,"o":19,"x":22,"-":27}[v])
            x+=width
        assert x==1


def rail(x,y,c):
    w,t=2,.121
    box(x,y,.452,w,t,.664,18)
    for h,k in ((.246,16),(.691,c),(.835,20)):
        box(x,y,h,2,.164,.107,k)


def straight():
    floor(["oooooooo","********"]+["........"]*6)
    rail(0,.9,24)


def corner():
    floor(["oooooooo","*******o"]+["......*o"]*6)
    rail(0,.9,29)
    box(.9,-.094,.452,.121,1.812,.664,18)
    for h,k in ((.246,16),(.691,29),(.835,20)):
        box(.9,-.094,h,.164,1.812,.107,k)


def entry():
    floor(["o......o","*.++++.*","..+..+..","..+..+..","..+..+..","..+..+..","..++++..","........"])
    for s in (-1,1):
        box(s*.877,.864,.58,.246,.25,.92,18)
        box(s*.877,.864,1.091,.211,.21,.118,27)
        for i in range(3):
            box(s*.877,.731,.369+.198*i,.111,.038,.097,24)


def arrow():
    floor(["...**...","..****..",".**..**.","**....**","...++...","..++++..",".++..++.","++....++"])


def target():
    floor(["..xxxx..",".x....x.","x..**..x","x.*--*.x","x.*--*.x","x..**..x",".x....x.","..xxxx.."])


def pulse():
    floor(["........","..+.....","..+..*..","..+..*..","*.+.o*.o","*.+.o*.o","*-+xo*+o","*-+xo*+o"])


items={
    straight:("Cyan rail","straight barrier",None,(-2,2.47,0,0)),
    entry:("Split rail","access gap",None,(0,2.47,0,0)),
    corner:("Corner rail","turn barrier",None,(2,2.47,0,0)),
    arrow:("Double chevron","direction floor",(2,.12,2),(-2,-2.47,0,0)),
    target:("Center spot","circle floor",(2,.12,2),(0,-2.47,0,0)),
    pulse:("Level meter","bars floor",(2,.12,2),(2,-2.47,0,0)),
}
slab=proxy(0,.06,0,2,.12,2)
bar=proxy(0,.504,-.9,2,.768,.164)
proxies={
    "straight":[slab,bar],
    "entry":[slab]+[proxy(s*.877,.635,-.864,.246,1.03,.25) for s in (-1,1)],
    "corner":[slab,bar,proxy(.9,.504,.094,.164,.768,1.812)],
}
route=[(-4.567,0),(4.581,0)]
