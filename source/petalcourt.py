"""Petalcourt. Four removable posts support a flared pavilion roof."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
category="structure"
title="Petalcourt   /   Tea pavilion"
theme=["spring","garden"]
palette.extend("393146 514653 716571 968582 b7a395 e0c9aa 513035 803e46 af525e dc7081 fba09a f8d9bf 517064 76a17c".split())
sides=(-1,1)


def canopy():
    box(0,0,.083,3.533,3.533,.166,22)
    for s in sides:
        box(1.704*s,0,.163,.187,3.792,.115,24)
        box(0,1.704*s,.163,3.792,.187,.115,24)
    profile=[(2.294,.253),(2.172,.212),(1.86,.284),(1.309,.476),(.793,.746),(.318,1.087)]
    for j,((r,z),(q,w)) in enumerate(zip(profile,profile[1:])):
        def course(a,b):
            return [(x*a,y*a,b) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        if w<z:
            loft([course(q,w),course(r,z)],18)
        else:
            loft([course(r,z),course(q,w)],16+j%2)
        for s in sides:
            for t in sides:
                rod((s*r,t*r,z+.039),(s*q,t*q,w+.039),.069,18,6)
    box(0,0,.196,4.586,4.586,.096,17)
    for s in sides:
        for t in sides:
            rod((s*2.212,t*2.212,.261),(s*2.397,t*2.397,.465),.077,18,6)
    box(0,0,1.144,.734,.734,.121,18)
    pot(0,0,1.196,[(0,.192),(.191,.224),(.411,.017)],21,8)


def post():
    box(0,0,.115,.357,.357,.23,18)
    pot(0,0,.225,[(0,.176),(.153,.133),(2.127,.119)],23,10)
    for z in (.387,2.166):
        pot(0,0,z,[(0,.145),(.064,.145)],21,10)
    box(0,0,2.369,.428,.428,.162,24)


def plinth():
    box(0,0,.084,4,4,.168,18)
    for j in range(8):
        for i in range(6):
            box((i-2.5)*2/3,(j-3.5)*.5,.177,.663,.496,.03,19+(i*3+j)%2)
    for s in sides:
        box(0,1.994*s,.114,3.961,.01,.036,21)


def screen():
    for s in sides:
        box(.702*s,0,1.03,.096,.105,2.06,22)
        box(.702*s,0,.072,.18,.332,.144,23)
    for z in (.236,1.019,1.99):
        box(0,0,z,1.398,.112,.094,23)
    box(0,0,.636,1.318,.078,.712,24)
    for i in range(4):
        x=(i-1.5)*.324
        for j in range(2):
            z=1.282+j*.432
            for s in sides:
                for t in sides:
                    rod((x+s*.162,0,z),(x,0,z+t*.216),.028,23)
            box(x,0,z,.025,.031,.443,22)
            box(x,0,z,.074,.087,.074,21)


def seat():
    for s in sides:
        box(.647*s,0,.212,.138,.42,.424,22)
        box(.647*s,0,.058,.229,.598,.116,23)
        box(.647*s,.213,.667,.102,.099,.576,23)
    box(0,.212,.83,1.652,.105,.179,24)
    box(0,0,.449,1.684,.541,.092,23)
    for j in range(3):
        box((j-1)*.529,-.042,.535,.502,.391,.089,28)
        box((j-1)*.529,-.042,.582,.456,.353,.029,29)


def tea():
    pot(0,0,0,[(0,.361),(.094,.347),(.168,.145),(.569,.109),(.646,.386)],22,8)
    pot(0,0,.636,[(0,.596),(.079,.589)],23,12)
    pot(0,0,.711,[(0,.491),(.016,.491)],21,12)
    pot(0,.132,.726,[(0,.13),(.099,.182),(.212,.122)],28,10)
    pot(0,.132,.935,[(0,.142),(.046,.038),(.088,.033)],29,8)
    rod((-.132,.132,.82),(-.288,.132,.967),.051,28,7)
    for s in sides:
        pot(s*.218,-.159,.726,[(0,.051),(.102,.085)],27,8)
        pot(s*.218,-.159,.828,[(0,.071),(.006,.07)],22,8)


items={
    plinth:("Paved plinth","garden footing",(4,.192,4),(0,0,0,0)),
    post:("Vermilion post","column pavilion",(.277,2.45,.277),[(1.562*x,1.562*y,.192,0) for x in sides for y in sides]),
    canopy:("Swept roof","canopy tile",(4.46,.324,4.46),(0,0,2.642,0)),
    screen:("Diamond screen","lattice panel",(1.504,2.05,.112),(0,1.562,.192,0)),
    seat:("Cushion seat","garden bench",(1.647,.837,.522),(-1.202,0,.192,90)),
    tea:("Tea service","garden table",(.975,.751,.975),(.985,.113,.192,0)),
}
route_height=1.117
route=[(0,1.882),(0,-1.061)]
