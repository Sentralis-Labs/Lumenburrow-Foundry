"""Kiwi Vine Pergolas. Two and a half metre orchard modules."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("402d32 684032 8c5337 a66a40 cb8551 e5ad6d fbe4a3 fff0ce 254732 3e713f 73a044 acbb51 253f51 487583 ba4439 f7b336".split())
theme=["classic","orchard","kiwi"]


def fruit(x,y,z,r):
    pot(x,y,z,[(0,.58*r),(.691*r,r),(1.84*r,.861*r),(2.28*r,.514*r)],18,6)


title="Kiwi Vine Pergolas"
category="structure"


def cluster(x,y,z,i):
    pot(x,y,z,[(0,.233),(.134,.416),(.272,.329)],24+i%3,7)
    for s in (-1,1):
        fruit(x+.156*s,y-.108,z-.17,.091)


def frame():
    for s in (-1,1):
        for t in (-1,1):
            box(1.109*s,.912*t,1.134,.149,.153,2.268,19)
            rod((1.106*s,.912*t,1.772),(.697*s,.912*t,2.248),.069,17,6)
        box(0,.912*s,2.256,2.5,.191,.158,20)
    for x in (-1.114,-.561,0,.561,1.114):
        box(x,0,2.361,.111,2.271,.098,18)


def tunnel():
    frame()
    for s in (-1,1):
        rod((1.051*s,-.831,.041),(1.072*s,-.841,2.389),.077,17,7)
        for i in range(4):
            cluster(.835*s,-.888+i*.594,2.392,i)
    for i in range(3):
        cluster(-.329+i*.329,-.667+.601*i,2.402,i)


def cordon():
    for x in (-1.133,1.133):
        box(x,0,.911,.118,.128,1.822,18)
    for z in (.574,1.131,1.71):
        rod((-1.183,0,z),(1.183,0,z),.024,28,5)
    for s in (-1,1):
        rod((.366*s,0,0),(.366*s,0,1.618),.065,17,7)
        rod((.364*s,0,.766),(.918*s,0,1.451),.046,19,6)
        for i in range(3):
            cluster((.267+.31*i)*s,0,1.66-.124*(i%2),i)


def endpost():
    box(0,0,1.161,.204,.198,2.322,19)
    box(0,0,2.25,.244,1.572,.185,18)
    for s in (-1,1):
        rod((0,0,1.783),(0,s*.598,2.263),.066,20,6)
        pot(0,s*.606,2.313,[(0,.08),(.19,.069)],28,7)
    rod((0,0,1.988),(-1.279,0,.124),.031,29,6)
    box(-1.264,0,.123,.291,.295,.246,28)


def nursery():
    box(0,0,.172,1.952,.685,.344,20)
    box(0,0,.337,1.806,.546,.067,17)
    for i in range(4):
        x=(i-1.5)*.422
        rod((x,0,.342),(x,0,1.077+.112*i),.034,18,5)
        for j in range(3):
            s=(-1)**j
            z=.566+.217*j+.038*i
            rod((x,0,z),(x+.139*s,-.073,z+.118),.023,25,5)
            pot(x+.131*s,-.077,z+.087,[(0,.057),(.052,.143),(.114,.068)],25+j%3,6)


def platform():
    for s in (-1,1):
        for t in (-1,1):
            box(.701*s,.484*t,.369,.112,.128,.738,18)
        box(0,.484*s,.21,1.491,.105,.106,19)
    box(0,0,.731,1.713,1.211,.143,20)
    for x in (-.734,.734):
        box(x,.514,1.222,.089,.096,.929,17)
    box(0,.514,1.659,1.596,.118,.121,20)
    box(0,-.566,.564,1.057,.144,.288,18)
    for i in range(3):
        box(0,-1.214+i*.247,.101*(i+1),1.047,.248,.202*(i+1),19+i%2)


items={
    frame:("Bare pergola","starter frame",None,(-2.5,2.511,0,0)),
    tunnel:("Fruiting pergola","hanging crop",None,(0,2.511,0,0)),
    cordon:("Double cordon","lateral training",(2.334,1.583,.237),(3.064,2.538,0,0)),
    endpost:("Wired head post","anchor",(.206,2.255,.199),(-3.09,-2.253,0,0)),
    nursery:("Kiwi nursery","four starts",(1.95,.641,.672),(.126,-2.235,0,0)),
    platform:("Picking stage","rear rail",(1.651,.792,1.13),(3.477,-2.529,0,0)),
}
proxies={slug:[proxy(s*1.098,1.078,t*.909,.214,2.156,.202) for s in (-1,1) for t in (-1,1)]+[proxy(0,2.369,0,2.5,.44,2.26)] for slug in ("frame","tunnel")}
route=[(-5.758,0),(5.769,0)]
