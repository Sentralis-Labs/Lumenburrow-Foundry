"""Sedgehide. Birdwatchers' boardwalk."""
from source.mesh import rod,pot,box,loft,palette
from source.collision import box as proxy
category="structure"
theme=["nature","marsh"]
title="Sedgehide   /   Wetland trail"
palette.extend("393039 573d38 754f3c 946446 b67f51 d2a062 d4be74 758354 506542 345557 497779 9db895".split())
sides=(-1,1)


def platform():
    for s in sides:
        for t in sides:
            box(s*.717,t*1.041,.243,.179,.196,.486,17)
        box(s*.717,0,.446,.164,2.4,.149,18)
    for j in range(12):
        box(0,(j-5.5)*.2,.547,1.8,.195,.106,19+j%2)
    for j in range(3):
        box(-.832,(j-1)*1.087,.993,.114,.139,1.011,17)
    box(-.831,0,1.411,.126,2.4,.087,20)


def corner():
    for s in sides:
        for t in sides:
            box(1.046*s,1.043*t,.243,.166,.167,.486,17)
        box(1.04*s,0,.437,.172,2.4,.147,18)
    for j in range(12):
        box(0,(j-5.5)*.2,.547,2.4,.196,.106,20-j%2)
    for j in range(3):
        box(-1.118,(j-1)*1.094,1.018,.12,.124,.994,17)
        if j>0:
            box((j-1)*1.094,1.094,1.018,.12,.124,.994,17)
    box(-1.118,0,1.411,.109,2.4,.113,18)
    box(0,1.094,1.411,2.4,.121,.113,18)


def blind():
    for s in sides:
        box(s*1.068,0,1.027,.136,.141,2.054,17)
    for j in range(9):
        if j in (5,6):
            continue
        box(0,0,.127+j*.221,2.133,.108,.215,23+j%2)
    box(0,-.108,1.138,2.211,.351,.078,19)


def screen():
    for x in (-.841,.841):
        box(x,0,.916,.117,.151,1.832,18)
    for j in range(18):
        x=(j-8.5)*.088
        pot(x,0,.041,[(0,.041),(1.611+.043*(j%4),.044)],21+j%2,5)
    for z in (.233,.949,1.486):
        box(0,-.049,z,1.761,.037,.052,24)


def shelter():
    for j in range(12):
        box(0,(j-5.5)*.2,.547,2.398,.196,.106,19+j%2)
    for s in sides:
        box(s*.992,0,.441,.169,2.4,.138,18)
        for t in sides:
            box(s*.989,t*.979,.243,.169,.179,.486,17)
    for s in sides:
        for t in sides:
            box(.989*s,.979*t,1.678,.109,.114,2.156,18)
        box(0,s*.982,2.766,2.266,.12,.319,19)
    for i in range(17):
        x=(i-8)*.141
        for s in sides:
            loft([[(x+u*s,t*s,3.372-.503*t+z) for u,t in
                   [(-.073,0),(.073,0),(.073,1.238),(-.073,1.238)]]
                  for z in (0,.148)],20+i%3)
    box(0,0,3.459,2.517,.217,.173,23)


def bench():
    for s in sides:
        box(.629*s,0,.243,.157,.57,.486,17)
        rod((s*.627,.196,.25),(s*.627,.287,.958),.058,18)
    for j in range(3):
        box(0,(j-1)*.163,.488,1.696,.152,.091,20-j%2)
    box(0,.257,.836,1.696,.097,.267,19)


items={
    platform:("Marsh walk","boardwalk railing",(1.8,.6,2.4),(0,-1.2,0,0)),
    corner:("Reedbed turn","deck corner",(2.4,.6,2.4),(0,1.2,0,0)),
    shelter:("Thatched hide","reed shelter",None,(2.4,1.2,0,0)),
    blind:("Observation slit","birdwatch screen",(2.207,2.034,.138),(2.401,2.332,.6,0)),
    screen:("Cane screen","reed mat",(1.774,1.742,.159),(3.531,1.2,.6,90)),
    bench:("Trail seat","timber bench",(1.614,.717,.521),(2.414,.516,.6,180)),
}

proxies={"shelter":[proxy(s*.989,1.678,t*.979,.11,2.156,.114) for s in sides for t in sides]+
         [proxy(0,.3,0,2.4,.6,2.4),proxy(0,3.147,0,2.4,.826,2.4)]}
route=[(0,2.194),(0,-1.873)]
route_height=1.529
