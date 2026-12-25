"""Crimsoncrate. Bog fruit packing shed."""
title="Crimsoncrate   /   Berry line"
from source.mesh import box,pot,rod,palette
from math import sin,cos,pi
palette.extend("36212e 583133 8d463c ba703a d89946 1d414c 236270 3c9489 86cab1 345833 628434 95ae4d a81b43 e74746 f3b19d".split())
category="structure"
theme=["rural","autumn"]


def binbox(x,y,z):
    box(x,y,z+.168,.685,.764,.336,19)
    for h in [.071,.292]:
        box(x,y,z+h,.719,.79,.063,17)
    box(x,y,z+.339,.61,.685,.026,28)
    for i in range(4):
        for j in range(4):
            pot(x+(i-1.5)*.143,y+(j-1.5)*.159,z+.341,[(0,.079),(.081,.044)],28+(j+i)%2,5)


def chute():
    for s in [-1,1]:
        for t in [-1,1]:
            h=.926+.296*t
            box(s*.431,t*.854,h/2,.091,.103,h,17)
        rod((s*.452,-1.093,.663),(s*.452,1.078,1.389),.095,19)
    # Cross rails seat each parallel grading rod without closing the fruit slots.
    for y in (-.854,.854):
        box(0,y,.849+y*.333,.937,.083,.096,19)
    for j in range(9):
        x=(j-4)*.091
        rod((x,-1.096,.557),(x,1.09,1.286),.036,22)
    for j in range(15):
        y=(j-7)*.124
        pot(.247*sin(j*2),y,.966+y*.333,[(0,.07),(.102,.057)],28+j%2,5)


def tumbler():
    for s in [-1,1]:
        x=s*.741
        box(x,0,.48,.139,.799,.96,21)
        rod((x-.092,0,.959),(x+.088,0,.959),.159,20,8)
        rod((s*.59,0,.959),(s*.703,0,.959),.606,22,12)
    for j in range(18):
        y=.54*cos(j*pi/9)
        z=.959+.54*sin(j*pi/9)
        rod((-.611,y,z),(.611,y,z),.086,19+j%2,5)
    rod((-.636,0,.959),(.636,0,.959),.422,28,10)
    box(.84,0,1.096,.081,.119,.419,17)
    rod((.789,0,1.263),(1.073,0,1.263),.054,18)


def drain():
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*.713,t*.419,.648,.111,.116,1.296,21)
    for j in range(3):
        z=.232+.452*j
        for s in [-1,1]:
            box(0,s*.429,z,1.543,.096,.124,19)
        for i in range(12):
            box((i-5.5)*.119,0,z,.056,.846,.04,23)


def scales():
    for s in [-1,1]:
        box(s*.707,0,.384,.117,.722,.768,18)
    box(0,0,.778,1.733,.942,.144,19)
    box(.287,0,.963,.912,.857,.237,21)
    binbox(.287,0,1.079)
    box(-.453,.047,1.214,.164,.137,.758,22)
    rod((-.451,-.13,1.514),(-.451,.129,1.514),.294,21,12)
    rod((-.451,-.162,1.514),(-.451,-.126,1.514),.246,8,12)
    rod((-.451,-.178,1.514),(-.329,-.178,1.663),.025,28)


def bins():
    for s in [-1,1]:
        box(s*.582,0,.076,.162,1.729,.152,17)
    box(0,0,.171,1.681,1.802,.085,18)
    for i in [-1,1]:
        binbox(i*.391,.423,.211)
    binbox(0,-.418,.529)
    box(0,-.418,.371,.675,.731,.331,19)


def sled():
    for s in [-1,1]:
        x=.512*s
        box(x,0,.104,.138,1.971,.208,17)
        rod((x,-.939,.093),(x,-1.382,.426),.097,18)
        box(x,.866,.619,.106,.089,1.07,18)
    box(0,.866,1.164,1.38,.132,.127,21)
    box(0,0,.219,1.242,1.995,.13,19)
    for j in [-1,0,1]:
        y=j*.566-.084
        box(0,y,.518,1.021,.518,.485,18)
        box(0,y,.755,1.087,.536,.077,20)
        for x in [-.356,.356]:
            box(x,y,.536,.087,.549,.553,22)


items={
    chute:("Berry grader","sorting chute",(.91,.989,1.87),(-2.875,2.024,0,0)),
    tumbler:("Slat washer","drum crank",(1.634,1.43,.894),(-.171,2.029,0,0)),
    drain:("Drain tower","drying trays",(1.492,1.254,.888),(2.724,2.036,0,0)),
    scales:("Field scale","weighing bench",(1.618,1.133,.905),(-2.764,-1.743,0,0)),
    bins:("Harvest boxes","cranberry bins",(1.576,.697,1.734),(-.152,-1.749,0,0)),
    sled:("Berry sled","covered freight",(1.167,.828,1.919),(2.727,-1.896,0,0)),
}
route=[(-4,0),(4,0)]
