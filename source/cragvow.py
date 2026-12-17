"""Cragvow. Weathered cliff shrine."""
from source.mesh import box,pot,loft,rod,palette
from source.collision import box as proxy
from math import cos,sin,tau
category="structure"
theme=["fantasy","mountain"]
title="Cragvow   /   Shrine ruins"
palette.extend("403848 574955 736571 90807d ad9481 c9ab86 647148 939249 ae5536 e69048 f5c164 375357".split())
sides=(-1,1)


def portal():
    for s in sides:
        x=1.534*s
        box(x,0,.163,1.056,1.127,.326,17)
        box(x,0,.448,.861,.989,.264,19)
        for j in range(4):
            pot(x,0,.57+j*.463,[(0,.476),(.436,.463),(.466,.434)],18+j%2,8)
        box(x,0,2.447,.949,.987,.202,20)
        for j in range(4 if s==1 else 2):
            loft([[(r*cos(a),y,2.51+r*sin(a)) for r,y in
                   [(1.134,-.482),(1.911,-.482),(1.911,.482),(1.134,.482)]]
                  for a in [(0 if s==1 else tau/2)+s*tau*(j+k)/24 for k in ((0,1) if s>0 else (1,0))]],18+j%3)
        for j in range(3):
            pot(x+s*.37,-.319,.307+j*.068,[(0,.171-j*.024),(.137,.115-j*.021)],22+j%2,6)


def offering():
    pot(0,0,0,[(0,.721),(.139,.752),(.242,.451),(.636,.33),(.734,.531)],18,6)
    pot(0,0,.718,[(0,.569),(.266,.773),(.336,.662),(.136,.36)],20,9)
    for j in range(8):
        a=j*tau/8
        pot(.39*cos(a),.39*sin(a),.898,[(0,.076),(.122,.113),(.197,.066)],24+j%3,7)


def lintel():
    loft([[(x,y,z) for x,y in [(-1.194,-.274),(.939,-.274),(1.172,-.114),
                                (1.182,.272),(-1.194,.272)]] for z in (0,.514)],18)
    for j in range(6):
        x=(j-2.5)*.336-.102
        for s in sides:
            rod((x,-.109,.523),(x+s*.114,.087,.523),.041,21)
    box(-.918,0,.274,.169,.591,.543,20)


def stump():
    box(0,0,.116,1.092,1.093,.232,17)
    pot(0,0,.224,[(0,.561),(.2,.445),(.903,.411)],19,10)
    for j in range(10):
        a=tau*j/10
        rod((.426*cos(a),.426*sin(a),.394),(.4*cos(a),.4*sin(a),1.116),.061,20,5)
    loft([[(.414*cos(a),.414*sin(a),z+k*cos(a)) for a in [tau*j/10 for j in range(10)]]
          for z,k in [(1.093,0),(1.415,.247)]],18)


def roof():
    box(0,0,.104,1.821,1.117,.208,18)
    for j in range(7):
        x=(j-3)*.25
        rod((x,-.555,.211),(x,.477,.311),.151,27,8)
        rod((x,-.604,.211),(x,-.534,.211),.14,21,8)
    box(0,.447,.266,1.823,.173,.411,17)
    pot(-.593,.444,.459,[(0,.191),(.177,.109),(.352,.041)],21,6)


def plinth():
    box(0,0,.124,1.471,1.168,.248,17)
    for s in sides:
        outline=[(.129,-.536),(.69,-.536),(.69,.536),(-.083,.536)]
        loft([[(s*x,s*y,z) for x,y in outline] for z in (.233,.646+s*.069)],19)
        box(s*.444,0,.344,.413,1.125,.107,21)
    for i in range(3):
        pot(.513,.232-i*.147,.695,[(0,.109),(.123,.058)],22+i%2,7)


items={
    portal:("Broken arch","shrine passage",None,(0,.415,0,0)),
    offering:("Offering stone","fruit bowl",(1.362,1.086,1.362),(1.912,-1.519,0,0)),
    lintel:("Fallen lintel","carved chevrons",(2.363,.528,.576),(-2.329,-1.457,0,12)),
    stump:("Fluted stump","broken column",(1.047,1.388,1.047),(-2.878,.613,0,7)),
    roof:("Roof fragment","tiles finial",(1.86,.471,1.138),(-2.192,2.224,0,-8)),
    plinth:("Split plinth","cracked pedestal",(1.452,.683,1.167),(1.978,2.382,0,9)),
}
proxies={"portal":[proxy(s*1.534,1.259,0,1.056,2.518,1.127) for s in sides]+
         [proxy(1.24,3.315,0,1.365,1.59,.969),proxy(-1.478,2.963,0,.931,.881,.969)]}
route=[(0,2.449),(0,-3.09)]
