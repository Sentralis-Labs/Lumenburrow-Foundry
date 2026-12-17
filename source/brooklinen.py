"""Brooklinen village washhouse, ground anchors in metres."""
from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy

palette.extend("854537 b66338 d9894c 446a78 577f88 8aa4a7 d6e4d8 ffefce".split())
title="Brooklinen   /   Wash day"
category="structure"
sides=(-1,1)


def boiler():
    pot(0,0,0,[(0,.441),(.109,.447),(.137,.384),(.52,.364)],6)
    box(0,-.351,.298,.308,.084,.243,5)
    for i in range(3):
        box((i-1)*.067,-.398,.319,.033,.017,.116,18)
    pot(0,0,.495,[(0,.32),(.166,.483),(.405,.502),(.45,.487)],17)
    pot(0,0,.921,[(0,.52),(.065,.514)],18)
    pot(0,0,.986,[(0,.474),(.108,.277),(.127,.124)],16)
    for i in sides:
        box(.514*i,0,.851,.158,.093,.055,5)
        box(.072*i,0,1.141,.036,.055,.089,5)
    box(0,0,1.19,.19,.055,.04,5)
    pot(.23,.344,.465,[(0,.09),(.841,.09),(.882,.129),(.93,.129)],5,8)


def trough():
    for i in sides:
        for j in sides:
            box(i*.428,j*.212,.283,.111,.1,.566,1)
        box(i*.53,0,.676,.077,.62,.39,2)
        box(0,i*.278,.676,1.067,.066,.39,2)
    box(0,0,.599,1.01,.52,.226,12)
    box(0,0,.49,1.126,.611,.075,1)
    for x in (-.421,-.018):
        rod((x,-.179,.676),(x,.324,1.217),.055,3)
    for j in range(12):
        box(-.219,-.142+.04*j,.725+.043*j,.406,.06,.044,7 if j%2 else 21)
    box(.31,-.273,.899,.199,.128,.056,23)


def clothesline():
    for i in sides:
        box(i*1.417,0,1.02,.113,.114,2.04,1)
        box(i*1.417,0,.136,.244,.236,.272,6)
        rod((i*1.417,0,1.85),(0,0,1.68),.021,0)
        for j in range(2):
            x=i*(.366+.621*j)
            h=.795+.261*j
            z=1.68+abs(x)*.12
            w=.278-.059*j
            loft([[(a,y,t) for a,y in [(x-w,-.041),(x+w,-.041),(x+w,.041),(x-w,.041)]]
                  for t in (z-h,z+.015)],(22 if i==1 else 11) if j else 23)
            box(x,0,z-h+.105,2*w+.002,.085,.06,19 if j else 17)
            for k in sides:
                box(x+k*w*.796,0,z+.015,.038,.101,.124,3)


def press():
    box(0,0,.367,.577,.535,.734,1)
    box(0,0,.759,.833,.57,.091,2)
    box(0,0,.849,.463,.351,.115,3)
    box(0,0,.951,.389,.314,.11,23)
    for i in sides:
        box(i*.32,0,1.077,.094,.145,.62,1)
    box(0,0,1.357,.79,.169,.125,2)
    box(0,0,1.037,.467,.352,.08,6)
    pot(0,0,1.064,[(0,.052),(.504,.052)],5,8)
    for j in range(4):
        pot(0,0,1.107+j*.049,[(0,.073),(.021,.073)],6,8)
    box(0,0,1.562,.491,.066,.067,3)


def linen():
    for i in sides:
        box(i*.541,0,.805,.078,.479,1.61,1)
    box(0,.219,.854,1.051,.044,1.429,0)
    for j in range(4):
        box(0,0,.122+.491*j,1.174,.5,.065,2)
        if j==3:
            break
        for i in sides:
            for k in range(2+(i*j>0)):
                z=.219+j*.491+k*.127
                box(i*.243,0,z,.436-.027*k,.41,.114,21+(k+j)%3)
                box(i*.243,-.203,z-.024,.404-.031*k,.018,.027,19)


def shelter():
    for i in sides:
        for j in sides:
            x=i*1.19
            y=j*.881
            h=2.235+.202*y
            box(x,y,h/2,.139,.147,h,1)
            box(x,y,.155,.221,.218,.31,6)
            rod((x,y,h-.454),(i*.761,y,h-.022),.069,2)
        box(0,i*.881,2.208+i*.178,2.56,.154,.133,1)
        rod((i*1.19,-1.11,2.062),(i*1.19,1.11,2.518),.112,1)
    for j in range(7):
        y=(j-3)*.338
        loft([[(x,t,2.325+.202*t+h) for x,t in [(-1.4,y-.181),(1.4,y-.181),(1.4,y+.181),(-1.4,y+.181)]]
              for h in (.009*j,.099+.009*j)],19+j%2)


items={
    boiler:("Copper boiler","furnace kettle",(.875,1.01,.847),(-2.07,-.535,0,0)),
    trough:("Washboard tub","rinse basin",(1.136,.899,.619),(1.98,-.535,0,0)),
    clothesline:("Drying line","laundry cloth",None,(-2.431,1.604,0,40)),
    press:("Soap press","screw mold",(.736,1.407,.539),(-.669,.069,0,0)),
    linen:("Linen shelf","folded towels",(1.161,1.66,.494),(2.09,1.141,0,-19)),
    shelter:("Wash shelter","lean shed",None,(0,0,0,0)),
}
proxies={
    "shelter":[proxy(1.19*i,1.12,.881*j,.167,2.24,.168) for i in sides for j in sides]
               +[proxy(0,2.358,0,2.8,.82,2.366)],
    "clothesline":[proxy(i*1.417,1,0,.158,2,.151) for i in sides]
                   +[proxy(0,1.281,0,2.61,1.079,.095)],
}
route=[(.365,2),(.365,-2)]
