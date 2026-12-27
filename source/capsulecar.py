"""Retro Sample Capsule Carriers. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "vehicle"
theme = ["retro","orbit","cargo"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("161532 2d2451 564083 6b74ba f5a64b f8e8c8 093d56 0fa6b5 fcd23d 515771 78e7f3 e54469".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)

title = "Retro Sample Capsule Carriers"

def wheel(x,y,r):
    rod((x,y-.109,r),(x,y+.109,r),r/cos(pi/10),D,10)
    for i in sides:
        rod((x,y+i*.104,r),(x,y+i*.137,r),r*.583,T,8)
        rod((x,y+i*.131,r),(x,y+i*.152,r),r*.276,W,6)


def sample(x,y,z,r,h,c):
    pot(x,y,z,[(0,r),(.91*h,r),(h,.668*r)],W,8)
    for v in (.137,.683):
        pot(x,y,z+h*v,[(0,r*1.093),(.098*h,r*1.096)],c,8)
    pot(x,y,z+h*.972,[(0,r*.676),(.1*h,r*.682)],S,8)


def trike():
    for i in sides:
        wheel(.506,i*.353,.234)
        rod((-.761,i*.097,.224),(-.334,i*.169,.716),.086,T)
    wheel(-.761,0,.224)
    box(.109,0,.411,1.207,.56,.234,H)
    box(-.342,0,.689,.291,.547,.413,S)
    box(-.361,0,.879,.318,.623,.124,B)
    box(.367,0,.543,.692,.611,.083,P)
    sample(.369,0,.578,.246,.734,C)


def ferry():
    for i in sides:
        y=i*.496
        box(0,y,.108,2.112,.311,.216,S)
        box(-.888,y,.224,.486,.331,.132,F)
        box(0,y,.257,1.345,.204,.167,H)
    box(0,0,.398,1.714,1.158,.157,T)
    for i in range(-1,2):
        for j in sides:
            sample(i*.514,j*.249,.469,.191,.434,G if i else C)
    box(-.911,0,.389,.169,.802,.21,H)
    box(-.998,0,.39,.046,.584,.11,B)


def cold():
    for x in (-.624,.624):
        for i in sides:
            wheel(x,.46*i,.249)
    box(0,0,.368,1.914,.854,.323,F)
    box(-.623,0,.684,.557,.815,.392,S)
    for j in range(4):
        box(-.619,0,.894+j*.063,.474,.734,.039,I)
        box(-.619,0,.914+j*.063,.423,.696,.034,D)
    rod((-.29,0,.851),(.921,0,.851),.376,W,10)
    for x in (-.209,.142,.789):
        rod((x,0,.851),(x+.114,0,.851),.406,B,10)


def sled():
    for i in sides:
        y=.315*i
        box(0,y,.057,1.776,.135,.114,D)
        rod((-.863,y,.053),(-1.115,y,.267),.073,F)
        rod((-.228,y,.079),(.012,y,.332),.078,I)
    box(0,0,.344,1.562,.834,.169,P)
    for x in (-.504,0,.504):
        rod((x,-.449,.631),(x,.449,.631),.241,W,8)
        for i in sides:
            rod((x,.449*i,.631),(x,.491*i,.631),.184,C,8)
    bend([(.522,-.306,.36),(.909,-.306,.984),(.909,.306,.984),(.522,.306,.36)],.047,H)


def hopper():
    for x in (-.563,.563):
        for i in sides:
            y=.536*i
            pot(x,y,0,[(0,.261),(.155,.209)],O,8)
            pot(x,y,.139,[(0,.224),(.2,.298)],F,8)
            pot(x,y,.332,[(0,.283),(.13,.227)],T,8)
            rod((x,y,.344),(x*.649,0,.542),.111,S,6)
    box(0,0,.544,1.356,.602,.283,H)
    sample(0,0,.669,.368,.587,P)
    for i in sides:
        box(.571*i,0,.783,.127,.53,.212,B)


def unicycle():
    wheel(0,0,.53)
    for i in sides:
        box(0,.189*i,.859,.197,.135,.78,T)
        box(0,.261*i,.865,.123,.047,.613,C)
    box(0,0,1.235,.779,.551,.181,H)
    sample(0,0,1.317,.213,.441,G)
    for i in sides:
        rod((.31*i,0,1.251),(.603*i,0,.167),.054,S)
        wheel(.603*i,0,.147)


def crawler():
    for i in sides:
        y=.427*i
        box(0,y,.178,1.574,.276,.356,D)
        box(0,y+.139*i,.181,1.378,.031,.18,H)
        for j in range(-2,3):
            rod((.261*j,y,.18),(.261*j,y+.186*i,.18),.123,I,8)
    box(0,0,.381,1.185,.704,.269,T)
    pot(0,0,.493,[(0,.284),(.107,.266)],S,8)
    sample(0,0,.587,.27,.985,C)
    box(-.35,0,.557,.213,.276,.226,D)
    box(-.446,0,.581,.084,.189,.117,B)


def sidecar():
    for x in (-.543,.543):
        wheel(x,-.256,.312)
        rod((x,-.256,.31),(x*.619,-.256,.667),.147,I)
    box(0,-.256,.648,.956,.381,.236,P)
    box(-.34,-.248,.83,.277,.349,.237,F)
    box(-.378,-.248,.957,.244,.421,.106,B)
    box(.149,.179,.449,.488,.711,.151,T)
    wheel(.278,.768,.226)
    rod((.278,.768,.226),(.261,.495,.484),.091,I)
    for x in (-.097,.297):
        sample(x,.461,.513,.169,.579,C)


items = {
    trike: ("Rush sample trike","tricycle",(1.87,1.35,1),(-4.5,1.967,0,0)),
    ferry: ("Six cell maglev ferry","maglev",(2.12,.93,1.31),(-1.5,1.967,0,0)),
    cold: ("Cryogenic capsule buggy","cooler",(1.92,1.26,1.23),(1.5,1.967,0,0)),
    sled: ("Triple capsule push sled","sled",(2.12,.99,.99),(4.5,1.967,0,0)),
    hopper: ("Quad thruster pod","hopper",(1.72,1.3,1.67),(-4.5,-1.967,0,0)),
    unicycle: ("Stabilized courier wheel","rider",(1.51,1.79,.56),(-1.5,-1.967,0,0)),
    crawler: ("Tracked core carrier","core",(1.58,1.64,1.24),(1.5,-1.967,0,0)),
    sidecar: ("Motorcycle sample sidecar","sidecar",(1.74,1.13,1.45),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
