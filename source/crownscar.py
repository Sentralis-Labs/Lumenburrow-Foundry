"""Crownscar. Limestone curtain wall on a two metre grid."""
from source.mesh import box,loft,palette
from source.collision import box as proxy
palette.extend("554854 726574 96888a b49c8f d4bea4 f2d492 3d6271 537d81".split())
title="Crownscar   /   Citadel"
category="structure"


def courses():
    box(0,0,1.2,2,.53,2.4,16)
    for j in range(6):
        runs=[(-1,-.45),(-.45,.49),(.49,1)] if j%2 else [(-1,.05),(.05,1)]
        for k,(a,b) in enumerate(runs):
            box((a+b)/2,0,j*.4+.2,b-a-.014,.592,.382,17+(2*j+k)%3)
    box(0,0,.116,2,.734,.232,17)
    box(0,0,2.399,2,.711,.154,20)


def curtain():
    courses()
    for x in (-.5,.5):
        box(x,0,2.753,.481,.584,.59,18)
        box(x,0,3.064,.556,.661,.123,20)


def arrow():
    courses()
    for s in (-1,1):
        box(s*.541,0,2.958,.918,.549,.98,18)
        box(s*.196,-.31,2.944,.172,.096,.94,19)
    box(0,0,3.479,2,.681,.193,20)
    box(0,-.277,2.706,.519,.142,.086,20)


def steps():
    courses()
    for j in range(4):
        h=.223*(j+1)
        x=-.75+j*.5
        box(x,0,2.47+h/2,.5,.542,h,18)
        box(x,0,2.47+h,.5,.673,.131,20)


def brace():
    loft([[(x*w,y*d+.442-d,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for z,w,d in [(0,.377,.442),(2.23,.221,.159)]],18)
    box(0,0,.144,.829,.981,.288,17)
    box(0,.138,1.141,.651,.687,.135,19)
    box(0,.276,2.19,.538,.41,.174,20)


def pillar():
    box(0,0,1.714,1,.96,3.428,17)
    for j in range(8):
        box(0,0,.207+j*.421,1.094,1.094,.396,18+j%2)
    for h,w in ((.161,1.215),(3.383,1.254),(3.605,1.439)):
        box(0,0,h,w,w,.25,20 if h>3 else 17)
    box(0,0,3.764,1.245,1.245,.128,22)


def gate():
    for s in (-1,1):
        box(s*1.47,0,1.481,1.06,1.472,2.962,17)
        for j in range(7):
            box(s*1.46,0,.2+j*.4,1.061,1.548,.382,18+j%2)
        box(s*1.46,0,.113,1.08,1.732,.226,17)
        box(s*1.46,0,2.336,1.08,1.694,.205,20)
        box(s*1.46,-.812,1.655,.53,.113,1.105,22)
        box(s*1.46,-.887,1.751,.264,.069,.296,21)
    box(0,0,2.963,4,1.53,1.014,18)
    box(0,0,3.476,4,1.724,.183,20)
    for x in (-1.5,-.5,.5,1.5):
        box(x,0,3.809,.56,1.528,.504,17)
        box(x,0,4.089,.654,1.662,.144,20)
    box(0,-.79,2.885,.413,.228,.958,20)


items={
    gate:("Guard passage","gateway banners",None,(0,0,0,0)),
    curtain:("Merlon wall","battlement curtain",(2,3.1,.693),(-3,0,0,0)),
    steps:("Stepped coping","incline cap",(2,3.18,.682),(3,0,0,0)),
    arrow:("Archer parapet","loophole embrasure",(2,3.54,.696),(5,0,0,0)),
    pillar:("Corner pier","return post",(1.094,3.776,1.094),(-4.547,0,0,0)),
    brace:("Raking buttress","reinforcement slope",(.781,2.213,.873),(4,-.736,0,0)),
}
proxies={"gate":[proxy(s*1.46,1.23,0,1.08,2.46,1.576) for s in (-1,1)]+[proxy(0,3.286,0,4,1.66,1.548)]}
route=[(0,2.176),(0,-2.176)]
