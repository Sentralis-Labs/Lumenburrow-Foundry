"""Cozy Croft Pastures. Four metre field boundaries and feeding stations."""
from source.collision import box as proxy
from source.mesh import box,pot,rod,loft,palette
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","highland","pasture"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.621*h,.951*r),(1.269*h,r),(1.791*h,.699*r),(2*h,.301*r)],c,n)



title="Cozy Croft Pastures"
category="structure"


def stones(x,w,n,rows):
    for j in range(rows):
        count=n+j%2
        for i in range(count):
            box(x+(i-(count-1)/2)*w/count,0,.123+j*.246,w/count,.512-.039*j,.246, (17,31,31,18)[(i*3+j)%4])
    for i in range(n):
        box(x+(i-(n-1)/2)*w/n,0,.246*rows+.057,w/n,.493,.114,25+i%2)


def wall():
    stones(0,4,7,4)
    for i in range(5):
        bun(-1.741+i*.736,-.142,1.112,.156,.113,26,5)


def arch():
    for s in (-1,1):
        stones(s*1.646,.708,1,9)
        rod((s*1.666,0,2.388),(0,0,3.143),.179,19,6)
    box(0,0,2.436,4,.554,.237,18)
    box(0,-.193,2.631,1.685,.201,.415,21)
    for s in (-1,1):
        rod((0,-.31,2.52),(.341*s,-.31,2.739),.056,18)


def gate():
    box(0,0,2.425,3.738,.181,.171,18)
    for s in (-1,1):
        box(s*1.721,0,1.877,.177,.177,1.199,19)
        bun(s*1.721,0,2.583,.134,.152,21)
    for s in (-1,1):
        stones(s*1.723,.554,1,5)
        for y in (.271,1.946):
            box(s*1.484,y,.646,.166,.17,1.292,18)
        for z in (.297,.641,.985):
            box(s*1.484,1.127,z,.112,1.833,.136,20)
        rod((1.556*s,.251,.203),(1.556*s,1.961,1.164),.069,19,5)
        for z in (.374,.986):
            box(s*1.567,.227,z,.253,.262,.105,17)


def trough():
    for s in (-1,1):
        box(s*.737,0,.153,.277,.856,.306,31)
        box(s*1.163,0,.581,.124,.874,.564,19)
        box(0,s*.393,.581,2.281,.132,.564,20)
    box(0,0,.355,2.311,.741,.166,18)
    box(0,0,.576,2.218,.674,.289,25)
    for i in range(4):
        box(-.772+i*.39,.11*(-1)**i,.719,.288,.038,.019,22)


def hay():
    for s in (-1,1):
        for x in (-.842,.842):
            rod((x,s*.38,.054),(x,-s*.57,1.365),.095,18,4)
            box(x,s*.38,.067,.169,.167,.134,17)
        for z in (.726,1.04,1.307):
            box(0,s*(z*.716-.415),z,2.074,.124,.136,20)
    for i in range(5):
        bun((i-2)*.354,0,1.104,.34,.492+.119*(i%2),21+i%2,6)


def byre():
    stones(0,4,6,5)
    for s in (-1,1):
        for y in (0,-1.825):
            box(s*1.727,y,1.234,.237,.221,2.468,18)
        box(1.727*s,-.925,2.371,.257,2.126,.22,19)
    for i in range(11):
        box((i-5)*.363,-.925,2.535,.363,2.426,.177,25 if i%2 else 24)
    box(0,-2.086,2.473,3.974,.144,.228,20)


items={
    wall:("Moss cap dyke","stone boundary",(4,1.098,.512),(-4,3.313,0,0)),
    arch:("Croft entry","wide arch",None,(0,3.313,0,0)),
    byre:("Rain shelter","covered wall",None,(4,3.313,0,0)),
    gate:("Twin open gates","folded rails",None,(-4,-3.313,0,0)),
    trough:("Spring trough","water basin",(2.45,.863,.891),(0,-3.313,0,0)),
    hay:("Hay cradle","feed rack",(2.08,1.455,1.095),(4,-3.313,0,0)),
}
proxies={
    "arch":[proxy(s*1.646,1.164,0,.708,2.328,.512) for s in (-1,1)]+[proxy(0,2.584,0,4,.513,.564)],
    "gate":[proxy(0,2.425,0,3.738,.171,.181)]+[proxy(s*1.721,1.842,0,.177,.996,.177) for s in (-1,1)]+[proxy(s*1.723,.672,0,.554,1.344,.512) for s in (-1,1)]+[proxy(s*1.484,.646,-1.145,.166,1.292,1.779) for s in (-1,1)],
    "byre":[proxy(0,.672,0,4,1.344,.512),proxy(0,2.524,.925,3.993,.196,2.426)]+[proxy(s*1.727,1.212,1.825,.237,2.424,.221) for s in (-1,1)]+[proxy(s*1.727,1.885,0,.237,1.082,.221) for s in (-1,1)],
}
route=[(-7.512,0),(7.533,0)]
