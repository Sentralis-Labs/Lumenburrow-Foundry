"""Walnut stair hall. Eight rises on 36 cm treads."""
from source.mesh import rod, box, pot, loft, palette
from source.collision import box as proxy

palette.extend("512d2b 774438 975437 c57b49 b88643 f1c574 305a58 3a7467".split())
title="Walnut   /   Stair hall"
category="structure"
sides=(-1,1)


def flight():
    for j in range(8):
        y=(j-3.5)*.36
        h=.16*(j+1)
        box(0,y,h-.034,1.44,.36,.068,19)
        box(0,y-.151,h-.114,1.384,.092,.092,17)
    for i in sides:
        for j in range(1,8):
            lo=(j-4)*.36
            loft([[(x,y,z+h) for x,y,z in [(i*.627-.052,lo,.16*j-.131),(i*.627+.052,lo,.16*j-.131),
                  (i*.627+.052,lo+.36,.16*j+.029),(i*.627-.052,lo+.36,.16*j+.029)]]
                  for h in (0,.104)],16)
        box(.627*i,-1.26,.046,.102,.338,.092,16)


def landing():
    for i in sides:
        for j in sides:
            box(.629*i,.624*j,.587,.136,.137,1.174,16)
            box(.629*i,.624*j,.137,.188,.188,.274,17)
        box(0,.603*i,1.123,1.437,.149,.176,17)
    for j in range(6):
        box((j-2.5)*.24,0,1.239,.238,1.44,.082,19)
    box(0,.664,1.706,1.421,.072,.859,22)
    for i in sides:
        box(i*.654,.66,1.706,.118,.119,1.021,17)
    box(0,.66,2.169,1.489,.118,.081,16)
    for j in range(5):
        box((j-2)*.246,.622,1.699,.19,.034,.694,23)


def newel():
    box(0,0,.579,.164,.164,1.158,16)
    for z in (.132,.871):
        box(0,0,z,.216,.216,.264,17)
        box(0,0,z+.117,.231,.231,.044,20)
    box(0,0,1.092,.256,.256,.081,17)
    pot(0,0,1.132,[(0,.06),(.096,.119),(.176,.074),(.192,.039)],21,8)


def rail():
    for j in range(8):
        z=j*.16
        y=(j-3.5)*.36
        box(0,y,z+.466,.063,.067,.932,17)
        for k in range(2):
            pot(0,y,z+.27+.375*k,[(0,.056),(.071,.049)],20,6)
    rod((0,-1.453,.821),(0,1.453,2.113),.073,16)
    rod((0,-1.417,.333),(0,1.417,1.592),.041,17)


def cupboard():
    box(0,0,.371,.961,.624,.742,22)
    box(0,0,.769,1.019,.658,.071,17)
    for i in sides:
        box(i*.221,-.324,.402,.409,.051,.602,23)
        box(i*.221,-.357,.401,.332,.034,.514,22)
        rod((i*.087,-.351,.45),(i*.087,-.426,.45),.033,21,8)
    box(0,0,.052,1.013,.66,.104,16)


def trim():
    box(0,0,.069,1.44,.139,.138,16)
    for i in sides:
        box(i*.647,0,.528,.139,.141,1.056,17)
        box(i*.647,0,.982,.167,.172,.077,20)
    for j in range(5):
        x=(j-2)*.228
        box(x,0,.521,.068,.064,.804,17)
        for i in sides:
            rod((x,0,.527),(x+i*.117,0,.78),.03,20)
            rod((x,0,.527),(x+i*.117,0,.276),.03,20)
    box(0,0,.988,1.44,.151,.119,16)


items={
    flight:("Oak flight","stair run",None,(0,0,0,0)),
    landing:("Turn landing","corner return",None,(0,2.16,0,0)),
    newel:("Brass newel","post finial",(.208,1.197,.208),[(-.763,-1.467,0,0),(.763,-1.467,0,0)]),
    rail:("Raking rail","balusters handrail",None,[(i*.684,0,.16,0) for i in sides]),
    cupboard:("Under stair press","storage cabinet",(.984,.794,.678),(.079,1.139,0,90)),
    trim:("Stairwell guard","balustrade trim",(1.434,1.038,.144),(-.642,2.16,1.28,90)),
}
proxies={
    "flight":[proxy(0,.16*(j+1)-.046,(3.5-j)*.36,1.44,.092,.36) for j in range(8)],
    "rail":[proxy(0,.463+j*.16,(3.5-j)*.36,.104,.926,.36) for j in range(8)],
    "landing":[proxy(0,1.191,0,1.44,.178,1.44),proxy(0,1.724,-.664,1.429,.888,.118)]+
              [proxy(i*.629,.55,j*.624,.138,1.1,.138) for i in sides for j in sides],
}
route_height=2.193
route=[(0,-1.309),(0,-2.259)]
