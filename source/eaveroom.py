"""Eaveroom. Low furniture for a converted garret."""
title="Eaveroom   /   Garret furniture"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import pi,cos,sin
category="furniture"
theme=["medieval","interior"]
palette.extend("2c2231 4e2c33 714031 995237 b76b3f d69352 eabf7f f8dfa0 224251 34696c 6eaa94 923340 c45043 4c5060 747788".split())


def handle(x,y,z):
    for s in [-1,1]:
        box(x+s*.053,y,z,.024,.061,.022,16)
    box(x,y-.033,z,.131,.025,.023,21)


def wardrobe():
    def cap(h):
        return [(x,y,h-.98*y) for x,y in [(-.754,-.352),(.754,-.352),(.754,.352),(-.754,.352)]]
    loft([[(-.754,-.352,0),(.754,-.352,0),(.754,.352,0),(-.754,.352,0)],cap(1.376)],18)
    loft([cap(1.376),cap(1.449)],20)
    for s in [-1,1]:
        x=s*.358
        box(x,-.369,.896,.699,.06,1.491,19)
        for z in [.484,1.256]:
            box(x,-.412,z,.546,.033,.596,18)
            box(x,-.434,z,.502,.021,.55,25)
        box(s*.061,-.445,.866,.061,.102,.12,21)
        for z in [.296,1.437]:
            box(s*.682,-.423,z,.124,.057,.081,16)


def trundle():
    for s in [-1,1]:
        box(0,s*.48,.279,2.09,.081,.337,18)
        box(s*1.014,0,.265,.096,1.033,.53,19)
    box(0,0,.489,1.938,.877,.211,23)
    box(-.662,0,.642,.372,.702,.129,22)
    box(.368,0,.562,1.101,.937,.119,27)
    for x in [.044,.139,.793]:
        box(x,0,.626,.053,.941,.018,28)
    box(-.004,-.869,.132,1.951,.918,.184,19)
    box(0,-.911,.263,1.774,.757,.141,22)
    box(0,-1.329,.153,2.021,.085,.306,18)
    for x in [-.53,.53]:handle(x,-1.397,.187)


def coffer():
    box(0,0,.254,1.193,.637,.508,19)
    for i in range(3):
        box(0,.035*i-.067,.5625+i*.109,.932-.074*i,.479,.109,[23,25,22][i])
    for s in [-1,1]:
        box(s*.488,0,.252,.064,.663,.498,16)
    line=[(x,.307+z*.34,.501+z) for x,z in [(-.614,0),(.614,0),(.614,.588),(-.614,.588)]]
    loft([line,[(x,y-.079,z) for x,y,z in line]],18)
    box(0,-.348,.417,.129,.064,.177,21)

def seat():
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*.236,t*.214,.157,.069,.063,.314,18)
        box(s*.246,0,.488,.059,.49,.062,20)
        box(s*.246,-.172,.398,.048,.062,.181,17)
        box(s*.236,.216,.564,.069,.079,.574,18)
    box(0,0,.296,.594,.542,.092,19)
    box(0,-.057,.382,.407,.366,.089,27)
    for j in range(3):
        box(0,.217,.584+j*.111,.437,.051,.087,20)


def drawers():
    for j in range(3):
        x=(j-1)*.484
        h=.103+(3-j)*.308
        box(x,0,h/2,.479,.606,h,17)
        box(x,0,h+.026,.481,.634,.052,20)
        for i in range(3-j):
            z=.218+i*.308
            box(x,-.313,z,.424,.058,.267,19)
            handle(x,-.371,z)


def screen():
    for i in range(3):
        x=(i-1)*.527
        k=(-1)**i*.19
        def layer(z,w,d):
            return [(x+s*w,s*k*(w/.264)+t*d,z) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        loft([layer(0,.264,.048),layer(1.341,.264,.048)],18)
        loft([layer(.196,.217,.052),layer(1.214,.217,.052)],24+i%3)
        for z in [.339,.416,1.061]:
            loft([layer(z,.232,.057),layer(z+.033,.232,.057)],22)
        for s in [-1,1]:
            pot(x+s*.241,s*k,1.311,[(0,.046),(.127,.027)],21,6)


items={
    wardrobe:("Eave wardrobe","sloping top",(1.508,1.522,.744),(-3.252,1.62,0,0)),
    screen:("Folding screen","teal panels",(1.568,1.341,.421),(0,1.62,0,0)),
    drawers:("Nesting drawers","step profile",None,(3.252,1.62,0,0)),
    coffer:("Linen coffer","folded cloth",(1.178,.742,.664),(-3.252,-1.42,0,0)),
    trundle:("Trundle bed","open pullout",None,(0,-1.42,0,0)),
    seat:("Study seat","low cushion",(.536,.696,.427),(3.252,-1.42,0,0)),
}
proxies={
    "drawers":[proxy((i-1)*.484,h/2,0,.479,h,.615) for i,h in enumerate([1.079,.771,.463])],
    "trundle":[proxy(0,.294,0,2.1,.588,1.035),proxy(0,.158,.954,2.01,.316,.837)],
}
route=[(-4.7,0),(4.7,0)]
