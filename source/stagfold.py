"""Stagfold. Alpine return trail."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
category="structure"
theme=["mountain","rural"]
title="Stagfold   /   Switchback"
palette.extend("3e3643 584c53 706164 8d786c a18c76 b79d7d caaf89 693f38 94583c e3994a 466046 7b8846".split())
sides=(-1,1)


def turn():
    box(0,0,.273,4,1.8,.546,18)
    box(0,0,.571,4,1.8,.058,21)
    for i in range(5):
        box((i-2)*.787,.751,.744,.772,.279,.307,17+i%3)
    for s in sides:
        box(1.876*s,-.048,.713,.249,1.231,.24,19)
    for j in range(3):
        box((j-1)*.561,-.264,.603,.474,.303,.018,22)


def incline():
    loft([[(x,y,z) for y,z in [(-1.5,0),(1.5,0),(1.5,.6)]]
          for x in (-1,1)],20)
    for j in range(7):
        y=(j-3)*.4
        box(0,y,.3+.2*y,1.465,.087,.052,19)
    for s in sides:
        rod((s*.934,-1.419,.067),(s*.934,1.418,.634),.064,17)


def lookout():
    loft([[(x,y,z) for x,y in [(-1,-.5),(-.46,-1),(.46,-1),(1,-.5),(1,1),(-1,1)]]
          for z in (0,.997)],17)
    box(0,0,1.092,2,2,.216,18)
    for j in range(5):
        box((j-2)*.381,-.861,1.331,.374,.234,.262,19)
    pot(0,-.479,1.187,[(0,.228),(.304,.181),(.361,.251)],23,8)
    pot(0,-.479,1.539,[(0,.277),(.076,.288)],25,10)
    rod((0,-.707,1.628),(0,-.251,1.628),.032,16)


def retaining():
    for j in range(3):
        n=4-j%2
        for k in range(n):
            box(0,(k+.5)*3/n-1.5,.10+j*.2,2-j*.032,3/n-.012,.2,17+(k+j)%4)
    box(0,0,.333,1.92,2.996,.49,17)


def rail():
    for j in range(4):
        y=(j-1.5)*.931
        z=.3+.2*y
        box(0,y,(z+.921)/2,.097,.139,z+.921,23)
        box(0,y,z+.784,.119,.146,.063,25)
    for h in (.662,1.213):
        rod((0,-1.5,h-.30),(0,1.5,h+.30),.063,24)


def stone():
    for s in sides:
        loft([[(s*x,y,z) for x,y in [(.034,-d),(.331,-d),(.621,-d*.65),(.711,d*.584),(.441,d),(.102,d)]]
              for z,d in ([(0,.721),(.771,.648),(1.368,.401)] if s>0 else
                          [(.866,.463),(.523,.65),(0,.72)])],18+(s+1)//2)
    for j in range(4):
        pot(.188+j*.098,-.543,.202*j,[(0,.192),(.166,.133)],26+j%2,6)


items={
    turn:("Hairpin landing","turn stone",None,(0,0,0,0)),
    incline:("Mountain ramp","trail crossbars",None,[(-1,-2.4,0,0),(1,-2.4,.6,180)]),
    lookout:("Compass lookout","marker platform",None,(1,-4.9,0,0)),
    retaining:("Retaining bed","fitted masonry",(2,.6,3),(1,-2.4,0,0)),
    rail:("Guide rail","incline fence",None,[(-1.912,-2.4,0,0),(1.912,-2.4,.6,180)]),
    stone:("Split boulder","moss crack",(1.294,1.123,1.23),(-2.986,.063,0,-9)),
}
proxies={"turn":[proxy(0,.30,0,4,.60,1.8),proxy(0,.751,-.751,3.925,.302,.279)],
         "incline":[proxy(0,.025*(j+1),(5.5-j)*.25,2,.05*(j+1),.25) for j in range(12)],
         "lookout":[proxy(0,.6,0,2,1.2,2),proxy(0,1.407,.498,.457,.414,.419)],
         "rail":[proxy(0,.932,0,.098,.713,2.986)]}
route=[(-1,.146),(1,.146)]
route_height=1.539
