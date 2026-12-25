"""Ridgecrop. Autumn field harvest."""
title="Ridgecrop   /   Earthen stores"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("342533 58372f 774733 965a36 c68147 dca360 f1d798 305341 54753b 819742 b6be62 762d42 a84154 d55e36 ff8c35".split())
category="structure"
theme=["rural","medieval"]


def root(x,y,z,r,c):
    pot(x,y,z,[(0,r*.244),(r*.912,r),(1.654*r,r*.64)],c,7)


def leaves(x,y,z,r,n):
    for j in range(n):
        a=j*2*pi/n
        loft([[(x+r*(u*cos(a)-i*w*sin(a)),y+r*(u*sin(a)+i*w*cos(a)),z+r*(h+k*d))
               for i,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for u,w,h,d in [(0,.056,0,.048),(.603,.342,.711,.082),(1,.032,.976+j%2*.364,.027)]],23+j%4)

def ridges():
    box(0,0,.066,2.6,3,.132,17)
    for x in [-.827,0,.827]:
        loft([[(x+u,y,z) for u,z in [(-.387,.131),(-.139,.33),(.139,.33),(.387,.131)]]
              for y in [-1.5,1.5]],18)
        for j in range(4):
            y=(j-1.5)*.721
            if j==0:
                for i in range(3):root(x+(i-1)*.135,y+.083*(i%2),.263,.095,21)
            else:
                leaves(x,y,.321,.336,5)



def carrots():
    pot(0,0,0,[(0,.631),(.147,.564),(.222,.421)],18,10)
    for i in range(6):
        a=i*pi/3
        x,y=.369*cos(a),.369*sin(a)
        pot(x,y,.114,[(0,.044),(.232,.099),(.259,.073)],29+i%2,7)
        leaves(x,y,.363,.178,4)
    leaves(0,0,.216,.269,5)


def bundle():
    for i in range(7):
        a=i*2*pi/7
        x,y=.152*cos(a),.152*sin(a)
        pot(x,y,0,[(0,.013),(.272,.054),(.471,.088),(.51,.052)],22,7)
        leaves(x,y,.502,.147,3)
    for z in [.281,.334]:pot(0,0,z,[(0,.228),(.031,.236)],18,12)


def fork():
    for i in range(5):
        x=(i-2)*.087
        rod((x,0,.392),(x,0,.136),.023,6,5)
        rod((x,0,.143),(x,-.085,.019),.021,6)
        box(x,-.088,.012,.021,.03,.024,6)
    box(0,0,.384,.418,.057,.052,5)
    rod((0,0,.388),(0,0,1.357),.036,20,8)
    for x in [-.126,.126]:
        rod((0,0,1.3),(x,0,1.457),.026,5)
    rod((-.151,0,1.456),(.151,0,1.456),.028,19,8)


def riddle():
    for s in [-1,1]:
        for y in [-.502,.502]:
            box(.714*s,y,.411,.071,.077,.822,18)
        box(.714*s,0,.823,.109,1.241,.193,19)
        box(.814*s,0,.864,.291,.085,.052,20)
        box(0,.559*s,.801,1.413,.097,.166,19)
    for i in range(15):box((i-7)*.091,0,.759,.018,1.086,.027,6)
    for i in range(11):box(0,(i-5)*.096,.779,1.372,.016,.013,6)
    for i in range(11):
        root(.496*cos(i*2.392),.281*sin(i*2.392),.766,.087+.009*(i%3),20+i%2)


def beets():
    box(0,0,.054,1.052,.789,.108,17)
    for x in [-.476,.476]:
        for y in [-.317,.317]:box(x,y,.241,.073,.092,.482,19)
    for j in range(3):
        z=.157+.132*j
        for s in [-1,1]:
            box(0,s*.376,z,1.053,.041,.099,20)
            box(s*.503,0,z,.041,.721,.099,19)
    box(0,0,.259,.92,.668,.313,17)
    for i in range(4):
        for j in range(3):
            x,y=(i-1.5)*.218,(j-1)*.205
            z=.342+.03*((i+j)%3)
            root(x,y,z,.123,27+(i+j)%2)
            leaves(x,y,z+.192,.126,3)


items={
    ridges:("Potato rows","ridged soil",None,(-3.034,2.228,0,0)),
    riddle:("Potato riddle","grid sieve",(1.466,.847,1.148),(0,2.228,0,0)),
    carrots:("Carrot hill","leaf crowns",None,(2.581,2.228,0,0)),
    fork:("Lifting fork","five tines",None,(-3.034,-1.612,0,0)),
    beets:("Beet crate","leafy harvest",(1.053,.463,.786),(0,-1.612,0,0)),
    bundle:("Parsnips","bound bunch",None,(2.581,-1.612,0,0)),
}
route=[(-5,0),(5,0)]
