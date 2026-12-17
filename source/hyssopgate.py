"""Hyssopgate. Apothecary front sharing Crustwick's three bay widths."""
from math import sin,cos,pi
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
category="structure"
theme=["medieval","village"]
title="Hyssopgate   /   Apothecary"
palette.extend("292639 443039 6e473c 866153 746673 988897 c6b89d f5dfb8 255451 417f68 95b15d b37837 efbd58 885b91".split())
sides=(-1,1)


def window():
    box(0,.025,1.5,2,.224,3,22)
    box(0,-.088,1.681,1.852,.066,1.564,24)
    for s in sides:
        box(.937*s,0,1.486,.126,.31,2.972,17)
        box(.431*s,-.153,1.667,.056,.078,1.438,18)
    for z in (.917,1.599,2.394,2.871):
        box(0,-.106,z,1.829,.226,.109,18)
    for j in range(6):
        x=(j-2.5)*.271
        pot(x,-.171,.966,[(0,.099),(.204,.103),(.277,.046),(.318,.042)],25 if j%2 else 29,8)
        pot(x,-.171,1.276,[(0,.047),(.046,.049)],27,8)
    for x in (-.656,0,.656):
        for s in sides:
            rod((x,-.161,1.645),(x+.19*s,-.161,1.994),.023,28)
            rod((x,-.161,2.339),(x+.19*s,-.161,1.994),.023,28)


def arch():
    for s in sides:
        box(.756*s,0,1.488,.288,.258,2.976,20)
        for j in range(7):
            box(.744*s,0,.14+j*.282,.312,.371,.273,21+j%2)
    box(0,0,2.673,1.342,.147,.362,22)
    for s in sides:
        box(.539*s,0,2.412,.249,.149,.301,22)
        box(.578*s,0,2.214,.099,.149,.183,22)
    for j in range(9):
        def end(t):
            a=t*pi/9
            return [(r*cos(a),y,1.936+r*sin(a)) for r,y in
                    [(.589,-.206),(.888,-.206),(.888,.206),(.589,.206)]]
        loft([end(j+.012),end(j+.988)],28 if j==4 else 21+j%2)
    box(0,0,2.889,1.8,.295,.222,17)


def shutter():
    box(0,.039,1.5,1.5,.14,3,22)
    for s in sides:
        x=.316*s
        box(.689*s,0,1.489,.122,.271,2.978,17)
        box(x,-.087,1.567,.611,.124,1.667,24)
        for j in range(9):
            box(x,-.163,.857+.172*j,.53,.071,.113,25)
        for z in (.751,2.353):
            box(x,-.178,z,.609,.114,.118,18)
        box(.078*s,-.211,1.531,.061,.055,.199,28)


def counter():
    for s in sides:
        box(.739*s,0,.483,.128,.42,.966,17)
        box(.739*s,0,.068,.214,.614,.136,20)
    box(0,.144,.522,1.481,.071,.795,24)
    box(0,0,.926,1.839,.613,.116,18)
    for j in range(3):
        x=(j-1)*.441
        pot(x,0,.981,[(0,.127),(.097,.174),(.207,.146)],24+j,8)
        pot(x,0,1.18,[(0,.158),(.069,.131)],28,8)
        pot(x,0,1.244,[(0,.037),(.053,.051)],27,8)


def mortar():
    box(0,0,.795,1.269,.113,.085,17)
    for s in sides:
        rod((.293*s,0,.798),(.283*s,0,.346),.019,28,6)
    pot(0,0,0,[(0,.243),(.051,.247),(.105,.166),(.294,.324),(.378,.344)],27,12)
    pot(0,0,.341,[(0,.376),(.069,.372)],28)
    pot(0,0,.407,[(0,.315),(.008,.315)],17)
    rod((-.119,0,.314),(.279,0,.669),.067,28,8)
    pot(.288,0,.601,[(0,.078),(.114,.091)],27,8)


def herbs():
    rod((-.914,0,.542),(.914,0,.542),.048,17,8)
    for j in range(6):
        x=(j-2.5)*.283
        pot(x,0,.025,[(0,.104),(.108,.127),(.391,.032)],24+j%3,7)
        pot(x,0,.374,[(0,.036),(.196,.029)],19,6)
        pot(x,0,.301,[(0,.072),(.056,.066)],28,8)
        for s in sides:
            pot(x+.064*s,-.087,0,[(0,.043),(.154,.059)],29 if j%2 else 26,5)


items={
    window:("Herb window","diamond glass",(2,3,.28),(-1.9,0,0,0)),
    arch:("Stone surround","arched entrance",None,(0,0,0,0)),
    shutter:("Shutter pair","painted slats",(1.5,3,.279),(1.65,0,0,0)),
    counter:("Jar counter","herbal jars",(1.791,.982,.603),(-1.9,-.619,0,0)),
    mortar:("Brass mortar","pestle sign",None,(1.65,-.304,2.011,0)),
    herbs:("Herb bar","flower bunches",None,(-1.9,-.254,2.211,0)),
}
proxies={"arch":[proxy(.744*s,1.49,0,.312,2.98,.369) for s in sides]+
                [proxy(0,2.601,0,1.176,.798,.341)]}
route=[(0,1.229),(0,-1.133)]
