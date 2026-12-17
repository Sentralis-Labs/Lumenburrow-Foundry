"""Pipledge. Orchard terrace in warm limestone."""
from source.mesh import box,loft,pot,palette
from source.collision import box as proxy
category="structure"
theme=["medieval","rural"]
title="Pipledge   /   Orchard terrace"
palette.extend("50393a 79524b 926557 a27d65 b79771 c9ac81 e4c897 4c5c35 759243 9cb552 cb5235 eb8b39".split())
sides=(-1,1)


def courses(w):
    box(0,0,.44,w-.061,1.947,.88,17)
    for i in range(3):
        count=int(w*1.5)+i%2
        for j in range(count):
            for s in sides:
                box(w*((j+.5)/count-.5),s*.905,.133+i*.278,w/count-.009,.19,.266,18+(j+i)%3)
    box(0,0,.865,w,2,.07,21)


def wall():
    courses(2)
    for s in sides:
        box(.881*s,.913,1.077,.192,.174,.354,20)
        box(.881*s,.913,1.274,.224,.212,.069,22)
    box(0,.913,1.047,1.748,.14,.296,19)


def corner():
    courses(2)
    box(-.907,.004,1.054,.186,1.991,.308,19)
    box(.093,.911,1.054,1.814,.178,.308,19)
    for i in range(4):
        box(-.907,(i-1.5)*.5,1.222,.186,.491,.055,21)
        box(.111+(i-1.5)*.442,.911,1.222,.433,.178,.055,21)


def cap():
    courses(1)
    for s in sides:
        box(.365,s*.759,1.133,.247,.274,.466,19)
        pot(.365,s*.759,1.327,[(0,.157),(.11,.179),(.329,.048)],21,6)
    box(.367,0,1.077,.204,1.419,.354,20)


def stair():
    for j in range(6):
        h=(j+1)*.15
        y=(j-2.5)*.3
        box(0,y,(h-.076)/2,1.937,.3,h-.076,18)
        box(0,y,h-.038,2,.3,.076,21-j%2)
        for s in sides:
            box(.926*s,y,h+.079,.148,.298,.158,19)


def ramp():
    for s in sides:
        loft([[(x,y,z) for y,z in [(-1.5,0),(1.5,0),(1.5,.9)]]
              for x in sorted([0,s*.889])],20)
        loft([[(x,y,z) for y,z in [(-1.5,0),(1.5,0),(1.5,1.057),(-1.5,.157)]]
              for x in sorted([s*.889,s*1.0])],18)


def planter():
    box(0,0,.187,1.387,.487,.374,17)
    for s in sides:
        box(0,s*.246,.364,1.469,.085,.148,21)
        box(s*.691,0,.364,.084,.488,.148,20)
    for j in range(5):
        x=(j-2)*.247
        pot(x,0,.362,[(0,.139),(.224,.171),(.353,.076)],23+j%3,7)
        pot(x,-.137,.524,[(0,.066),(.083,.091),(.135,.058)],26+j%2,6)


items={
    corner:("Terrace corner","return parapet",None,(0,0,0,0)),
    wall:("Retaining wall","straight parapet",None,(2,0,0,0)),
    cap:("Terminal bay","finial posts",None,(3.5,0,0,0)),
    stair:("Orchard stair","stone risers",None,(2,-1.9,0,0)),
    ramp:("Cart incline","slope kerbs",None,(0,-2.5,0,0)),
    planter:("Berry box","fruit hedge",(1.434,.66,.547),(2,.449,.9,0)),
}
proxies={
    "corner":[proxy(0,.45,0,2,.9,2),proxy(-.907,1.074,0,.186,.348,2),proxy(.093,1.074,-.911,1.814,.348,.178)],
    "wall":[proxy(0,.45,0,2,.9,2),proxy(0,1.078,-.913,1.953,.356,.166)],
    "cap":[proxy(0,.45,0,1,.9,2),proxy(.365,1.138,0,.219,.476,1.835)],
    "stair":[proxy(0,.075*(j+1),.3*(2.5-j),2,.15*(j+1),.3) for j in range(6)],
    "ramp":[proxy(0,.025*(j+1),(8.5-j)/6,2,.05*(j+1),1/6) for j in range(18)],
}
route=[(-.411,.322),(3.047,.322)]
route_height=1.818
