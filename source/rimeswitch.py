"""Rimeswitch. Snowbound dogleg staircase with a full landing."""
from source.mesh import box,pot,rod,palette
from source.collision import box as proxy
category="structure"
theme=["winter","mountain"]
title="Rimeswitch   /   Alpine pass"
palette.extend("30394c 475669 718599 94b5c3 c2dde3 e3f3f0 683e37 a75938 ea783e ffb545 2d6075 52a7c0".split())


def stairs():
    for i in range(12):
        j=i%6
        s=-1 if i<6 else 1
        h=(i+1)*.157
        y=s*(2.5-j)*.333-.717
        box(s*.751,y,h*.5,1.502,.333,h,17+i%2)
        for k in range(3):
            box(s*.751+(k-1)*.495,y,h-.042,.491,.329,.085,18+(k+i)%2)
        box(s*1.421,y,h+.071,.157,.332,.142,19)
        box(s*1.421,y,h+.154,.164,.334,.039,21)
    box(0,.999,.471,3.004,1.434,.942,18)
    for j in range(6):
        box((j-2.5)*.495,.999,.917,.492,1.429,.051,19)
    for j in range(4):
        y=-1.644+j*.624
        h=1.187-j*.144
        box(0,y,h,.088,.092,h*2,22)
    rod((0,-1.644,2.321),(0,.228,1.446),.062,23,6)


def fence():
    for s in (-1,1):
        box(s*1.073,0,.671,.142,.151,1.342,22)
        box(s*1.073,0,.058,.237,.711,.116,17)
        rod((s*1.073,0,.714),(s*1.073,.297,.098),.063,22)
    for i in range(6):
        box(0,0,.274+i*.178,2.389,.099,.093,23)
        box(0,0,.326+i*.178,2.389,.111,.024,21)


def marker():
    pot(0,0,0,[(0,.256),(.24,.166)],18,7)
    for i in range(8):
        pot(0,0,.221+i*.246,[(0,.056),(.247,.056)],24 if i%2 else 21,8)
    box(0,0,1.649,.543,.082,.412,24)
    for s in (-1,1):
        rod((0,-.064,1.792),(.187*s,-.064,1.551),.038,16)
    box(0,-.064,1.551,.375,.066,.043,16)
    box(0,-.084,1.643,.037,.033,.101,21)


def ice():
    for s in (-1,1):
        pot(.803*s,.182,0,[(0,.242),(1.411,.169)],18,6)
    box(0,0,1.424,2.098,.612,.243,18)
    box(0,0,1.567,2.133,.627,.126,21)
    for j in range(13):
        h=(j*5%9)*.12
        pot((j-6)*.151,-.171+.176*(j%2),h,[(0,.006),(1.234-h,.071),(1.355-h,.132)],19+j%3,6)


def channel():
    box(0,0,.069,1.232,2.512,.138,17)
    box(0,0,.148,.874,2.512,.045,26)
    for s in (-1,1):
        for j in range(6):
            y=(j-2.5)*.418
            box(.513*s,y,.226,.266,.414,.314,18+j%2)
            box(.534*s,y,.401,.261,.412,.079,21)
            box(.183*s,y,.172,.229,.036,.013,27)


def cairn():
    for j in range(6):
        r=.596-.076*j
        z=.224*j
        x=.076*(j%2)
        pot(x,0,z,[(0,r*.75),(.146,r),(.25,r*.79)],17+j%3,6+j%2)
        pot(x,0,z+.212,[(0,r*.873),(.063,r*.669)],21,7)
    pot(.077,0,1.387,[(0,.111),(.281,.056)],24,6)


items={
    stairs:("Switchback stairs","stair alpine",None,(0,0,0,0)),
    fence:("Snow fence","slats drift",(2.368,1.312,.241),(-2.071,2.336,0,0)),
    marker:("Avalanche marker","warning pole",(.281,2.104,.279),(-2.128,-1.201,0,0)),
    ice:("Ice fringe","icicle curtain",None,(-2.937,.752,0,0)),
    channel:("Melt channel","runoff stone",(1.208,.411,2.512),(2.351,-.566,0,0)),
    cairn:("Summit cairn","snow marker",(.782,1.321,.831),(2.379,1.636,0,0)),
}
proxies={"stairs":[proxy(-.751 if i<6 else .751,(i+1)*.0785,.717-(-1 if i<6 else 1)*(2.5-i%6)*.333,1.502,.157*(i+1),.333) for i in range(12)]+[proxy(0,.471,-.999,3.004,.942,1.434)]}
route_height=1.862
route=[(-.736,-1.01),(.736,-1.01)]
