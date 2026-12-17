"""Tiderise. Lamplit quay steps and mooring gear."""
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
from math import cos,sin,tau
title="Tiderise   /   Quay steps"
category="structure"
theme=["coastal","urban"]
palette.extend("283440 404852 66656a 88807b a39b8a c7b99b 694138 955833 d48b46 f8bf5b ffe296 346360".split())
sides=(-1,1)


def lamp(x,y,z):
    pot(x,y,z,[(0,.169),(.135,.118),(.806,.065),(.918,.197)],16,8)
    pot(x,y,z+.883,[(0,.166),(.341,.195)],26,6)
    pot(x,y,z+1.21,[(0,.24),(.159,.086),(.241,.043)],27,8)
    for i in range(6):
        a=tau*i/6
        rod((x+.162*cos(a),y+.162*sin(a),z+.903),(x+.194*cos(a),y+.194*sin(a),z+1.226),.024,16)


def stairs():
    for j in range(7):
        z=(j+1)*.16
        y=(j-3)*.36
        box(0,y,(z-.079)/2,2.062,.36,z-.079,18)
        for s in sides:
            box(.529*s,y,z-.0395,1.055,.36,.079,20+(j%2))
            box(.982*s,y,z+.106,.186,.36,.212,19)
    for s in sides:
        lamp(.982*s,.996,1.322)


def edge():
    box(0,0,.51,2.4,1.986,1.02,17)
    for j in range(3):
        for i in range(j%2+3):
            w=2.4/(j%2+3)
            box((i+.5)*w-1.2,-.927,.171+j*.337,w-.01,.146,.331,18+(i+j)%3)
    for i in range(4):
        box((i-1.5)*.6,0,1.066,.599,2,.108,20)


def post():
    box(0,0,.078,.531,.548,.156,17)
    pot(0,0,.147,[(0,.144),(.569,.124),(.698,.193)],22,8)
    rod((-.439,0,.653),(.439,0,.653),.092,23,8)
    for j in range(4):
        pot(0,0,.221+j*.074,[(0,.171),(.068,.184)],24,10)


def cradle():
    box(0,0,.129,1.628,.738,.258,18)
    for s in sides:
        box(s*.611,0,.539,.238,.397,.773,22)
        rod((s*.683,-.298,.919),(s*.683,.298,.919),.141,16,8)
    rod((-.571,0,.595),(.571,0,.595),.209,27,10)
    for s in sides:
        rod((.386*s,0,.595),(.451*s,0,.595),.28,16,10)


def capstan():
    pot(0,0,0,[(0,.508),(.166,.471),(.28,.278),(.718,.228),(.795,.441),(.982,.441)],27,10)
    for j in range(4):
        a=tau*j/4+.33
        rod((0,0,.881),(.874*cos(a),.874*sin(a),.881),.061,23)
    pot(0,0,.976,[(0,.308),(.106,.292)],16,10)
    for j in range(3):
        pot(0,0,.352+.104*j,[(0,.332),(.087,.325)],24,10)


def gauge():
    box(0,0,1.326,.25,.243,2.652,22)
    box(0,-.141,1.363,.306,.055,2.337,21)
    for j in range(18):
        w=.247 if j%3==0 else .129
        box(-.131+w/2,-.184,.281+j*.124,w,.045,.039,16)
    box(0,0,.178,.511,.481,.356,17)
    box(0,0,2.599,.483,.437,.142,27)


items={
    stairs:("Quay steps","lamp stairs",None,(0,-2.26,0,0)),
    edge:("Wharf block","waterfront edge",(2.4,1.12,2),[(x,0,0,0) for x in (-2.4,0,2.4)]),
    post:("Belaying post","cross pin",(.529,.81,.523),(-2.816,.532,1.12,0)),
    cradle:("Mooring cradle","guide roller",(1.579,.927,.651),(2.306,.53,1.12,0)),
    capstan:("Capstan drum","winding bars",(.856,1.053,.874),(-2.366,-2.163,0,0)),
    gauge:("Tide gauge","level marks",(.403,2.603,.361),(1.798,-1.342,0,0)),
}
proxies={"stairs":[proxy(0,(j+1)*.08,(3-j)*.36,2.101,(j+1)*.16,.36) for j in range(7)]+
         [proxy(.982*s,2.003,-.996,.277,1.401,.298) for s in sides]}
route_height=2.065
route=[(-3.211,.264),(3.171,.264)]
