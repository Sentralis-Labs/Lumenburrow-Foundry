"""Hearthpine. Turf hall with an open smoke bay."""
title="Hearthpine   /   Longhouse"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("302435 51302c 754131 985636 ba7a43 e8ac59 f4d391 47514a 727964 586735 879242 e44b24 ffa136".split())
category="structure"
theme=["medieval","rural"]


def roof():
    for s in [-1,1]:
        for j in range(7):
            y=j*.54
            z=2.389-y*.607
            xw=1.5 if j>=2 else 1.499
            for a,b in ([(-xw,xw)] if j>=2 else [(-xw,-.677),(.677,xw)]):
                profile=[(s*y,z),(s*(y+.54),z-.328),(s*(y+.54),z-.043),(s*y,z+.285)]
                loft([[(x,p,q) for p,q in profile[::s]] for x in [a,b]],25+j%2)
        rod((-1.5,s*3.766,.166),(1.5,s*3.766,.166),.166/cos(pi/8),17,8)
        for x in [-1.36,1.36]:
            rod((x,s*3.707,.128),(x,s*.034,2.312),.131,18,6)
    for x in [-1.124,1.124]:
        box(x,0,2.638,.752,.286,.197,17)


def gable():
    for s in [-1,1]:
        for i in range(6):
            y=s*(1.132+i*.381)
            h=4.692-abs(y)*.607
            box(0,y,h/2,.214,.376,h,18+i%2)
        box(0,s*.873,1.219,.389,.231,2.438,17)
        for i in range(5):
            z=.192+i*.411
            for t in [-1,1]:
                rod((.219,.871*s,z),(.219,(.877+.087*t)*s,z+.159),.034,21)
                rod((.219,(.877+.087*t)*s,z+.159),(.219,.871*s,z+.318),.034,20)
        rod((.151,3.522*s,2.587),(.151,-.631*s,5.133),.147,17,6)
    box(0,0,2.398,.377,2.304,.237,17)
    for j in range(5):
        box(0,0,2.654+j*.427,.201,1.904-j*.074,.426,18+j%2)
    rod((.1,0,3.411),(.232,0,3.411),.627,21,12)
    rod((.222,0,3.411),(.251,0,3.411),.521,17,12)
    for j in range(8):
        y,z=cos(pi*j/4),sin(pi*j/4)
        rod((.271,.134*y,3.411+.134*z),(.271,.447*y,3.411+.447*z),.044,21)


def wall():
    for j in range(7):
        box((j-3)*.416,0,1.277,.413,.218,2.554,18+j%2)
    for s in [-1,1]:
        box(1.368*s,0,1.301,.261,.373,2.602,17)
        rod((1.318*s,0,1.659),(.563*s,0,2.534),.146,20)
    for z in [.114,2.49]:
        box(0,0,z,3,.327,.228,17)


def vent():
    for s in [-1,1]:
        for t in [-1,1]:
            box(.691*s,1.084*t,.636,.163,.161,1.272,17)
        box(0,1.081*s,.207,1.473,.173,.414,19)
        rod((-.702,1.083*s,.736),(.702,1.083*s,.736),.064,20,6)
    box(0,0,1.273,1.777,2.667,.151,17)
    loft([[(s*w,t*d,h) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]] for w,d,h in [(.944,1.437,1.334),(.824,.141,1.906)]],25)
    box(0,0,1.899,1.744,.273,.152,18)


def hearth():
    for j in range(14):
        a=j*pi/7
        pot(1.172*cos(a),.509*sin(a),0,[(0,.193),(.146,.236),(.299,.141)],23+j%2,7)
    box(0,0,.071,1.83,.794,.142,16)
    for j in range(4):
        rod((-.833,-.214,.188+j*.046),(.831,.223-j*.123,.191+j*.044),.108,17,7)
        pot((j-1.5)*.382,0,.243,[(0,.161),(.183,.2),(.39+.143*(j%3),.031)],27+j%2,6)


def dais():
    box(0,0,.22,2.622,1.178,.44,18)
    for i in range(7):
        box((i-3)*.384,0,.471,.379,1.274,.102,19+i%2)
    box(0,0,.571,2.38,1.081,.147,21)
    box(-.921,0,.714,.473,.876,.179,22)
    for j in range(5):
        box(.535,(j-2)*.219,.671,1.433-.041*j,.231,.091,17+j%2)


items={
    roof:("Turf roof","smoke opening",None,[(x,0,2.086,0) for x in [-3,0,3]]),
    gable:("Sunwheel entry","carved lintel",None,[(4.5,0,0,0),(-4.5,0,0,180)]),
    wall:("Stave bay","post wall",(3,2.604,.327),[(x,s*3.118,0,0) for x in [-3,0,3] for s in [-1,1]]),
    vent:("Smoke hood","ridge cap",None,[(x,0,4.002,0) for x in [-3,0,3]]),
    hearth:("Fire ring","hearth stones",(2.621,.412,1.31),(0,0,0,0)),
    dais:("Fur dais","sleeping platform",(2.651,.676,1.257),[(x,2.238,0,0) for x in [-2.819,0,2.819]]),
}
proxies={"gable":[proxy(0,1.317,s*1.963,.323,2.634,2.405) for s in [-1,1]]+[proxy(0,3.348,0,.319,2.137,1.513)]}
route=[(5.29,0),(1.78,0)]
