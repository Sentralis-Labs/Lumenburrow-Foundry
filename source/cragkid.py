"""Cragkid. Mountain dairy yard."""
title="Cragkid   /   Goat farm"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("573438 824635 ad663b d99854 f4c978 355547 63834e 99af59 ddc563 534853 817374 b2a183".split())
category="structure"


def boulder(x,y,z,r,h,c):
    loft([[(x+r*w*cos(i*pi/4),y+r*w*.774*sin(i*pi/4),z+k*h) for i in range(8)] for w,k in [(.944,0),(1,.682),(.764,1)]],c)


def run():
    for i in range(4):
        x=(i-1.5)*1.047
        boulder(x,.146*(-1)**i,0,.73,.334*(i+1),25+i%3)
    for i in range(3):
        box(1.59,.388+.324*i,1.312,.719,.349,.091,18)
    for s in [-1,1]:
        box(1.59+.263*s,1.031,.641,.119,.139,1.282,16)


def shelter():
    for s in [-1,1]:
        x=1.649*s
        for i in range(8):
            box(x,0,.151+i*.29,.132,2.711,.278,18+i%2)
        loft([[(t,y,z) for y,z in [(-1.34,2.271),(1.347,2.271),(.017,3.22)]] for t in [x-.061,x+.061]],17)
        for i in range(6):
            box(x*.81,(i-2.5)*.426,.642,.547,.419,.088,19)
        for y in [-.907,.907]:
            rod((x,y,.164),(x*.685,y,.604),.059,16)
        box(x,-1.366,1.169,.212,.177,2.338,16)
        loft([[(t,y*s,z) for y,z in [(0,3.222),(1.662,2.041),(1.662,2.224),(0,3.408)]] for t in [-1.887,1.887]][::s],21)
        for j in range(6):
            t=(j-2.5)*.694
            rod((t,0,3.413),(t,s*1.661,2.228),.037,22)
    box(0,1.28,1.161,3.369,.13,2.322,17)
    box(0,0,3.382,3.922,.177,.162,16)


def brush():
    pot(0,0,0,[(0,.424),(.179,.461),(.284,.118),(1.592,.105)],16,8)
    box(0,0,1.512,1.289,.177,.169,17)
    for s in [-1,1]:
        x=.512*s
        rod((x,0,1.55),(x,0,.507),.047,25,7)
        for j in range(8):
            pot(x,0,.509+j*.108,[(0,.154),(.057,.234),(.097,.159)],19+j%2,8)


def leaves():
    pot(0,0,0,[(0,.721),(.14,.68),(.262,.117),(1.646,.096)],17,8)
    for i in range(7):
        a=i*pi*2/7
        x,y=.585*cos(a),.585*sin(a)
        rod((0,0,1.417),(x,y,1.732),.058,19)
        rod((x,y,1.737),(x,y,1.191),.028,17)
        for j in range(3):
            t=a+j*2.094
            rod((x,y,1.337),(x+.188*cos(t),y+.188*sin(t),.956+j*.066),.113,21+j,5)


def milk():
    for s in [-1,1]:
        for t in [-1,1]:
            box(.74*s,.327*t,.259,.121,.141,.518,16)
        box(.824,.361*s,.961,.112,.099,1.271,18)
        box(.781,.133*s,1.016,.067,.096,1.156,17)
    for i in range(5):
        box(0,(i-2)*.19,.516,1.944,.183,.111,19)
    box(.824,0,1.59,.133,.881,.133,16)
    box(1.041,0,.988,.462,.687,.187,22)
    pot(-.817,-.652,0,[(0,.177),(.382,.211),(.467,.142),(.519,.153)],26,10)


def yard():
    for i in range(8):
        a,b=i*pi/4,(i+1)*pi/4
        x,y=1.339*cos(a),1.339*sin(a)
        pot(x,y,0,[(0,.089),(.958,.092),(1.069,.031)],18,6)
        for h in [.187,.467,.758]:
            rod((x,y,h),(1.339*cos(b),1.339*sin(b),h),.059,19)
    for i in range(3):
        pot((i-1)*.617,0,0,[(0,.309),(.262+i*.173,.264)],17,8)
        pot((i-1)*.617,0,.261+i*.173,[(0,.257),(.052,.252)],20,8)


items={
    shelter:("Twin lofts","goat shelter",None,(0,1.911,0,0)),
    run:("Climbing slabs","rock run",(4.287,1.036,1.163),(-4.519,1.717,0,0)),
    brush:("Grooming roller","double brush",(1.336,1.348,.34),(-4.927,-.293,0,0)),
    milk:("Milking platform","head gate",(1.935,1.138,.966),(3.766,-1.526,0,0)),
    yard:("Kid ring","play stumps",(2.413,.964,2.413),(3.717,1.633,0,0)),
    leaves:("Browse tree","leaf feeder",(1.283,1.645,1.283),(-1.812,-1.934,0,0)),
}
proxies={"shelter":[proxy(s*1.339,.371,0,.506,.742,2.549) for s in [-1,1]]+
    [proxy(s*1.647,1.284,0,.155,2.568,2.767) for s in [-1,1]]+
    [proxy(0,1.166,-1.287,3.121,2.332,.125),proxy(0,2.846,0,3.429,.995,3.061)]}
route=[(0,2.589),(0,-2.472)]
