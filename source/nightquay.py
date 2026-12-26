"""Neon Water Taxi Stations. Four metre spans with a flush boarding edge."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
palette.extend("17152d 282655 484381 7168a4 c0bade fff5ce db2868 ff69ae 136e91 24c6d8 8affee f97445 ffbc31 ffe371 7154cf bcaaff".split())
theme=["retro","neon","canal"]

title="Neon Water Taxi Stations"
category="structure"


def deck():
    box(0,0,.219,3.94,2.76,.438,16)
    box(0,0,.469,4,3,.094,18)
    for i in range(8):
        x=i*.5-1.75
        box(x,.114,.538,.486,2.772,.044,17 if i%2 else 18)
        box(x,-1.386,.538,.48,.228,.044,28 if i%2 else 16)
    box(0,-1.456,.374,4,.086,.088,25)


def pier():
    deck()
    for s in (-1,1):
        pot(s*1.67,-1,.551,[(0,.164),(.21,.128),(.24,.19),(.311,.19)],16,8)
        pot(s*1.67,-1,.714,[(0,.146),(.058,.146)],27,8)


def shelter():
    deck()
    for s in (-1,1):
        box(1.786*s,1.215,1.84,.244,.32,2.573,16)
        box(1.786*s,1.045,1.86,.114,.04,2.196,23)
        rod((1.786*s,1.215,2.209),(1.786*s,-.446,3.12),.09,18,6)
    box(0,.283,3.193,4,2.333,.206,16)
    box(0,-.879,3.194,3.978,.053,.087,23)
    for j in range(5):
        box(0,1.277-.438*j,3.311,3.841,.089,.048,30)


def booth():
    deck()
    box(-1.06,.86,1.614,1.245,.801,2.124,30)
    box(-1.06,.458,1.914,1.128,.153,1.296,16)
    box(-1.06,.372,2.094,.921,.063,.622,24)
    for j in range(3):
        box(-1.432,.337,1.893+.149*j,.096,.038,.081,26)
        box(-1.08,.337,1.893+.149*j,.442-j*.072,.038,.062,25)
    box(-1.06,.307,1.494,.817,.287,.166,17)
    box(-1.06,.167,1.488,.416,.047,.051,28)
    box(-1.06,.821,2.704,1.392,.963,.122,22)


def bench():
    deck()
    for x in (-1.226,0,1.226):
        box(x,.862,.763,.147,.503,.432,16)
    box(0,.883,.973,3.321,.426,.12,16)
    for i in range(4):
        x=(i-1.5)*.799
        box(x,.759,1.055,.76,.656,.132,23)
        box(x,1.114,1.345,.76,.131,.642,22)
        box(x,1.032,1.577,.69,.048,.074,27)


def rail():
    deck()
    for j in range(5):
        box(-1.92+j*.96,1.267,1.114,.132,.151,1.132,16)
    for j in range(3):
        box(0,1.267,.842+.307*j,4,.089,.066,24)
    box(0,1.267,1.686,4,.201,.137,25)


def sign():
    deck()
    box(1.328,1.031,2.003,.224,.25,2.902,16)
    box(.054,1.037,3.007,3.352,.377,1.067,30)
    box(.054,.846,3.007,3.221,.09,.938,16)
    for j in range(6):
        box(-1.33+j*.124,.784,3.008,.124,.064,.119+j*.104,28)
    box(-.347,.784,3.008,.524,.061,.226,28)
    for j in range(3):
        box(.347+j*.433,.784,3.008,.269,.07,.551,25 if j!=1 else 26)


items={
    pier:("Taxi berth","bollard mooring",None,(-4,2.63,0,0)),
    shelter:("Rain canopy","covered waiting",None,(0,2.63,0,0)),
    booth:("Fare machine","ticket dispenser",None,(4,2.63,0,0)),
    bench:("Waiting seats","bench platform",None,(-4,-2.63,0,0)),
    rail:("Safety railing","guard fence",None,(0,-2.63,0,0)),
    sign:("Direction board","arrow sign",None,(4,-2.63,0,0)),
}
proxies={fn.__name__:[proxy(0,.28,0,4,.56,3)]+extra for fn,extra in zip(items,[
    [proxy(s*1.67,.71,1,.356,.3,.356) for s in (-1,1)],
    [proxy(s*1.786,1.84,-1.215,.244,2.56,.32) for s in (-1,1)]+[proxy(0,3.193,-.283,4,.206,2.333)],
    [proxy(-1.06,1.65,-.766,1.29,2.18,1.024)],
    [proxy(0,.84,-.762,3.2,.56,.66),proxy(0,1.357,-1.114,3.2,.62,.134)],
    [proxy(0,1.151,-1.267,4,1.182,.169)],
    [proxy(1.328,1.527,-1.031,.224,1.934,.25),proxy(.054,3.007,-1.037,3.352,1.067,.377)]
])}
route=[(-6.35,0),(6.35,0)]
