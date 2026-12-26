"""Retro Street Couriers. Parcel service characters in static poses."""
from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
palette.extend("753d2f ab6141 da9467 f9c08b".split())
title="Retro Street Couriers"
theme=["retro","street","courier"]
category="animal"


def ball(p,r,c,n=6):
    x,y,z=p
    pot(x,y,z-r,[(0,.469*r),(.953*r,r),(1.674*r,.752*r),(2*r,.318*r)],c,n)



def courier(z,feet,hands,lean,c,stripe,gear):
    x,y=lean
    for s,(fx,fy,lift) in zip((-1,1),feet):
        box(fx,fy-.044,lift+.078,.173,.314,.156,16)
        box(fx,fy-.091,lift+.132,.184,.252,.064,stripe)
        knee=(fx*.58+s*.042,fy*.485-.128,(z+.112+lift)/2)
        rod((fx,fy,lift+.089),knee,.084,18,6)
        rod(knee,(s*.1,0,z),.106,17,7)
        ball(knee,.113,c,5)
    rod((0,0,z-.066),(x,y,z+.443),.229,c,8)
    box(0,0,z,.456,.389,.108,16)
    for s,hand in zip((-1,1),hands):
        elbow=((hand[0]+x)/2+s*.212,(hand[1]+y)/2+.054,(hand[2]+z+.312)/2-.126)
        rod((x+s*.121,y,z+.338),elbow,.095,c,6)
        rod(elbow,hand,.078,17,6)
        ball(hand,.094,stripe,6)
        ball(elbow,.101,18,5)
    h=z+.614
    ball((x,y,h),.245,16,8)
    pot(x,y,h+.066,[(0,.251),(.111,.221),(.216,.107)],c,8)
    box(x,y-.183,h+.004,.401,.144,.142,18)
    box(x,y-.258,h+.017,.347,.018,.069,stripe)
    if gear=="wing":
        for s in (-1,1):
            rod((x+.186*s,y,h+.064),(x+.358*s,y+.103,h+.287),.069,stripe,5)
    if gear=="radio":
        rod((x+.179,y,h),(x+.299,y,h),.126,23,8)
        rod((x+.254,y,h),(x+.282,y,h+.368),.023,16,5)
        ball((x+.282,y,h+.367),.049,29)
    if gear=="cap":
        box(x,y-.188,h+.123,.485,.417,.051,27)


def crate(x,y,z,w,d,h,c):
    box(x,y,z,w,d,h,c)
    box(x,y,z,.078,d+.016,h+.021,26)
    box(x,y,z,w+.016,d+.029,.058,16)


def express():
    courier(.826,[(-.16,-.305,0),(.149,.322,.233)],[(-.439,.277,.793),(.279,-.586,1.291)],(0,-.247),29,24,"wing")
    crate(0,.101,1.184,.453,.401,.496,19)


def stack():
    courier(.936,[(-.181,.112,0),(.181,-.109,0)],[(-.302,-.412,.979),(.302,-.412,.979)],(0,.099),22,27,"cap")
    for i in range(2):
        crate(.047*i,-.417,1.121+.249*i,.613-.095*i,.408,.245,27+i)


def board():
    courier(.806,[(-.246,.021,.156),(.259,.104,.156)],[(-.676,-.212,1.165),(.642,.211,1.262)],(.071,-.143),19,25,"radio")
    box(0,.039,.114,1.213,.376,.084,16)
    for s in (-1,1):
        box(.391*s,.039,.036,.246,.319,.072,23)
        box(.574*s,.039,.167,.144,.379,.074,29)
    crate(.099,.169,1.157,.434,.331,.381,24)


def roll():
    courier(.913,[(-.192,-.192,0),(.191,.124,0)],[(-.416,-.212,.846),(.447,.155,.893)],(.088,-.052),28,26,"wing")
    box(.054,.162,1.22,.372,.22,.553,16)
    for i in range(3):
        rod((-.271,.262,.742+i*.188),(.451,.262,1.261+i*.188),.117,(19,24,29)[i],8)
        rod((.439,.262,1.252+i*.188),(.489,.262,1.286+i*.188),.122,26,8)


def drone():
    courier(.892,[(-.14,.018,0),(.134,-.121,0)],[(-.317,-.457,1.298),(.297,-.457,1.298)],(-.041,-.052),23,29,"radio")
    box(0,-.477,1.266,.621,.342,.106,16)
    crate(0,-.477,1.164,.329,.219,.212,27)
    for s in (-1,1):
        rod((s*.237,-.477,1.291),(s*.528,-.477,1.461),.049,22,6)
        pot(s*.528,-.477,1.447,[(0,.185),(.052,.185)],25,9)


def runner():
    courier(.898,[(-.138,.08,0),(.231,-.251,0)],[(-.492,-.283,1.726),(.331,-.386,.879)],(-.057,-.144),27,29,"cap")
    box(-.493,-.269,1.835,.243,.084,.298,16)
    box(-.493,-.321,1.856,.184,.031,.212,24)
    crate(.319,-.38,.676,.303,.261,.344,30)


items={
    express:("Wing express","running carrier",(.589,1.691,.817),(-2.407,1.936,0,0)),
    stack:("Box porter","double parcel",(.686,1.807,.72),(0,1.936,0,0)),
    board:("Hover messenger","board pilot",(.837,1.737,.508),(2.407,1.936,0,0)),
    roll:("Poster courier","rolled prints",(.587,1.804,.584),(-2.407,-1.936,0,0)),
    drone:("Drone handler","delivery robot",(.733,1.804,.868),(0,-1.936,0,0)),
    runner:("Signature runner","hand scanner",(.681,1.773,.578),(2.407,-1.936,0,0)),
}
route=[(-4.216,0),(4.33,0)]
