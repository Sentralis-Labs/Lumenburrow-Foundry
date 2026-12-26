"""Castle Hound Kennels. Timber runs with red tile dog houses."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("251f2c 493339 6e4330 925235 b87141 d99652 f5cc87 fff1c6 384758 606778 96a0a7 305953 459481 8b2534 c74639 f6ad33".split())
theme=["classic","castle","kennel"]


title="Castle Hound Kennels"
category="structure"


def lodge():
    box(0,0,.076,1.351,1.684,.152,18)
    box(0,.724,.618,1.271,.098,1.023,19)
    for s in (-1,1):
        box(.591*s,0,.616,.113,1.479,1.021,20)
        box(.454*s,-.702,.602,.358,.107,1.012,19)
        for i in range(4):
            box(.474*s,-.778,.247+i*.227,.391,.064,.183,20)
    box(0,-.711,.998,1.275,.154,.219,18)
    loft([[(-.661,y,1.094),(.661,y,1.094),(0,y,1.539)] for y in (.779,-.779)],21)
    for i in range(-6,7):
        rod((.121*i,-.912,1.567-abs(i)*.082),(.121*i,.917,1.567-abs(i)*.082),.101,29+i%2,8)
    box(0,-.813,.991,.466,.063,.148,22)
    for x in (-.156,.156):
        rod((x,-.819,.996),(x,-.858,.996),.036,18,7)


def run():
    for s in (-1,1):
        box(.926*s,0,.714,.148,.201,1.428,18)
        box(.926*s,0,1.416,.148,.223,.104,25)
    for z in (.196,1.146):
        box(0,0,z,1.754,.138,.148,19)
    for i in range(-6,7):
        rod((i*.128,0,.241),(i*.128,0,1.126),.034,24,7)


def latch():
    for s in (-1,1):
        box(.919*s,0,.819,.162,.213,1.638,18)
        pot(.919*s,0,1.614,[(0,.123),(.19,.023)],31,7)
    for i in range(-5,6):
        box(.151*i,0,.762,.129,.128,1.036-.008*i*i,20+i%2)
    for z in (.384,.981):
        box(0,-.081,z,1.851,.091,.103,18)
    rod((-.771,-.146,.393),(.768,-.146,.988),.052,19,6)
    box(.745,-.151,.831,.466,.095,.094,24)
    box(.711,-.213,.836,.082,.072,.209,31)


def collars():
    for s in (-1,1):
        box(.64*s,0,.061,.171,.756,.122,18)
        box(.64*s,0,.789,.121,.138,1.48,19)
    box(0,0,1.313,1.516,.155,.186,20)
    for j,x in enumerate([-.413,0,.413]):
        rod((x,0,1.31),(x,-.224,1.31),.033,24,7)
        for i in range(12):
            def link(k):
                return x+.163*cos(k*pi/6),-.174,1.072+.266*sin(k*pi/6)
            rod(link(i),link(i+1),.032,27+j,6)
        box(x,-.181,.769,.137,.077,.122,31)


def bowls():
    for s in (-1,1):
        box(.568*s,0,.119,.116,.624,.238,18)
        pot(.34*s,0,.247,[(0,.193),(.206,.291),(.232,.289)],26,10)
        pot(.34*s,0,.477,[(0,.245),(.009,.248)],27 if s<0 else 19,10)
    box(0,0,.207,1.385,.663,.099,20)


def hurdle():
    for s in (-1,1):
        box(s*.759,0,.064,.193,.769,.128,18)
        box(s*.759,0,.587,.122,.156,1.174,20)
        for z in (.256,.51,.764):
            box(s*.759,-.101,z,.131,.061,.053,31)
    for i in range(9):
        rod((-.81+i*.18,0,.622),(-.63+i*.18,0,.622),.074,29 if i%2 else 23,8)


items={
    lodge:("Tiled dog house","gable roof",(1.293,1.212,1.581),(-3.207,2.113,0,0)),
    run:("Kennel rail","barred run",(2,1.221,.161),(.027,1.943,0,0)),
    latch:("Kennel gate","sliding latch",(2,1.138,.176),(2.027,1.943,0,0)),
    collars:("Collar pegs","hanging straps",(1.387,1.367,.34),(-3.122,-1.816,0,0)),
    bowls:("Double hound bowl","water and feed",(1.371,.442,.643),(.062,-1.712,0,0)),
    hurdle:("Training hurdle","striped pole",(1.631,.672,.196),(3.145,-1.923,0,0)),
}
route=[(-5.012,0),(5.014,0)]
