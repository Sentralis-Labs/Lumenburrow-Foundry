"""Brackroot. Tidal woodland."""
from source.mesh import box,pot,rod,palette
from source.collision import box as proxy
from math import sin,cos,pi
title="Brackroot   /   Mangroves"
theme=["coast","nature"]
category="vegetation"
categories={"arch":"structure","mud":"structure","reef":"structure"}
palette.extend("392c37 59403a 865442 986e4b b89763 244940 427049 81a047 bdd16b 865f68 b79688 f4e3b3".split())


def roots():
    for i in range(5):
        x,y=cos(i*pi*.4),sin(i*pi*.4)
        pot(.854*x,.854*y,0,[(0,.103),(.278,.069)],17,4)
        rod((.854*x,.854*y,.242),(.518*x,.518*y,.653),.087,18)
        rod((.518*x,.518*y,.631),(.055*x,.055*y,1.097),.119,17)
    pot(0,0,.916,[(0,.165),(1.367,.096)],17,5)
    for i in range(3):
        x,y=.692*cos(i*2.094),.692*sin(i*2.094)
        z=2.293+.244*i
        rod((0,0,1.554),(x,y,z),.084,18)
        pot(x,y,z-.116,[(0,.37),(.247,.906),(.713,.514)],21+i,4)


def spikes():
    for i in range(12):
        a=i*2.399
        r=.199*(i+1)**.5
        pot(r*cos(a),r*sin(a),0,[(0,.067),(.184,.044),(.287+.084*(i%4),.014)],17+i%3,4)


def pod():
    for i in range(3):
        x,y=.176*cos(2.094*i),.176*sin(2.094*i)
        z=.449+i*.119
        pot(x,y,0,[(0,.034),(.199,.056),(z,.027)],22,5)
        pot(x,y,z-.046,[(0,.079),(.092,.094),(.179,.026)],20,5)
        for s in [-1,1]:
            rod((x,y,z+.029),(x+s*.167,y-.069,z+.175),.059,23+i%2,5)


def mud():
    pot(0,0,0,[(0,.712),(.127,.615),(.266,.358)],19,11)
    pot(.041,0,.263,[(0,.168),(.014,.167)],16,9)
    for i in range(9):
        x,y=.542*cos(i*pi*2/9),.542*sin(i*pi*2/9)
        pot(x,y,.099,[(0,.092),(.11,.052)],20,6)
    rod((-.511,-.158,.196),(-.182,-.297,.258),.087,18,7)
    for y in [-.358,-.235]:
        pot(-.173,y,.226,[(0,.036),(.109,.049)],16,6)


def reef():
    pot(0,0,0,[(0,.673),(.223,.514),(.561,.238)],16,8)
    for i in range(24):
        a=i*2.399
        r=.117*(i+1)**.5
        x,y=r*cos(a),r*sin(a)
        z=.602-.756*r
        rod((x*.66,y*.66,z-.039),(x*1.156,y*1.156,z+.206),.128,25+i%2,7)
        rod((x*1.102,y*1.102,z+.172),(x*1.192,y*1.192,z+.23),.091,27,7)


def arch():
    for s in [-1,1]:
        for t in [-1,1]:
            pot(1.57*s,.47*t,0,[(0,.243),(.612,.173)],17,6)
            rod((1.57*s,.47*t,.543),(1.15*s,0,1.261),.196,18,7)
        rod((1.15*s,0,1.209),(1.214*s,0,2.176),.232,17,7)
        rod((1.214*s,0,2.108),(.752*s,0,2.667),.207,18,7)
        rod((.752*s,0,2.637),(-.083*s,0,2.802),.208,17,6)
        for i in range(4):
            x=s*(1.213-i*.291)
            pot(x,.122,-.016+i*.153+2.432,[(0,.161),(.347,.447),(.577,.226)],21+i%3,6)
            if i<3:
                rod((x,-.139,2.692+i*.142),(x-.119*s,-.146,1.536+i*.338),.033,22)


items={
    roots:("Prop mangrove","stilt roots",(.877,2.42,.864),(-2.812,.189,0,0)),
    arch:("Root tunnel","arch canopy",None,(0,2.072,0,0)),
    spikes:("Air roots","pneumatophores",None,(1.619,.157,0,0)),
    pod:("Live propagules","mangrove pods",None,(-1.71,-1.512,0,0)),
    mud:("Mudskipper hollow","burrow",(.893,.258,.861),(1.448,-1.582,0,0)),
    reef:("Oyster colony","shell bed",(1.14,.624,1.096),(3.025,-.464,0,0)),
}
proxies={"arch":[proxy(s*1.349,1.183,0,.714,2.366,1.12) for s in [-1,1]]+[proxy(0,2.785,0,1.992,.674,.517)]}
route=[(0,2.226),(0,-3.056)]
