"""Flintwatch. Broken hill fort stair and upper lookout."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
category="structure"
theme=["medieval","ruins"]
title="Flintwatch   /   Tower ruins"
palette.extend("302d3c 4a4452 656171 807c80 9b9591 c0b599 4c5344 738054 5d3831 935a38 9a4140 d99042".split())
sides=(-1,1)


def stair():
    for j in range(8):
        y=(j-3.5)*.334
        h=(j+1)*.157
        box(0,y,(h-.037)/2,1.804,.334,h-.037,17)
        for i in range(3):
            box((i-1)*.608,y,h-.043,.603,.331,.086,18+(j+i)%3)
        for s in sides:
            box(.973*s,y,(h+.104)/2,.131,.329,h+.104,18+j%2)


def landing():
    box(0,0,.57,3.2,2.4,1.14,17)
    for j in range(4):
        y=(j-1.5)*.6
        for k in range(5):
            box((k-2)*.64,y,1.192,.637,.596,.128,18+(j+k*3)%3)
        for s in sides:
            box(1.564*s,y,.614,.127,.571,1.087,19)
    for s in sides:
        for j in range(3):
            box(0,1.17*s,.211+j*.364,3.186,.105,.328,18+j%2)


def parapet():
    for j in range(4):
        x=(j-1.5)*.541
        for k in range([3,1,2,3][j]):
            box(x,0,k*.264+.132,.538,.429,.264,18+(j+k)%3)
    for s in sides:
        box(.811*s,0,.845,.557,.467,.125,21)
    pot(-.317,0,.249,[(0,.173),(.216,.129)],22,6)
    pot(.151,.016,.518,[(0,.162),(.147,.087)],23,6)


def slit():
    for s in sides:
        for j in range(6):
            box(.437*s,0,.161+j*.317,.721,.416,.322,18+(j+int(s))%2)
    box(0,0,.317,1.584,.439,.634,17)
    box(0,0,1.831,1.585,.477,.237,21)
    box(0,0,2.069,1.631,.496,.241,18)
    for s in sides:
        box(s*.134,-.214,1.176,.126,.152,1.182,20)


def brace():
    box(0,0,.094,1.561,.361,.188,24)
    box(-.623,0,.793,.217,.186,1.586,25)
    rod((-.613,0,1.433),(.602,0,.136),.139,25)
    for x,z in ((-.624,1.378),(.551,.154)):
        rod((x,-.138,z),(x,.138,z),.073,17,8)


def socket():
    pot(0,0,0,[(0,.299),(.207,.253),(.354,.162)],19,8)
    pot(0,0,.31,[(0,.054),(1.816,.041)],25,8)
    pot(0,0,2.109,[(0,.088),(.152,.014)],27,6)
    for j in range(3):
        x=.029+j*.244
        z=1.742-.051*j
        box(x+.12,.036*(j%2),z,.248,.052,.519-.102*j,26)
    box(.247,-.038,1.701,.065,.039,.206,27)


items={
    stair:("Tower steps","stone ascent",None,(0,-2.536,0,0)),
    landing:("Lookout landing","stone deck",(3.2,1.256,2.4),(0,0,0,0)),
    parapet:("Rubble parapet","broken stone",(2.155,.691,.425),(-.437,.942,1.256,0)),
    slit:("Arrow loop","wall slit",(1.586,2.18,.429),(-1.327,-.211,1.256,90)),
    brace:("Raking brace","timber support",(1.483,1.14,.276),(2.389,.259,0,0)),
    socket:("Flag socket","fort banner",(.478,2.107,.458),(.941,.726,1.256,0)),
}
proxies={"stair":[proxy(0,.0785*(j+1),(.334*(3.5-j)),1.804,.157*(j+1),.334) for j in range(8)]}
route_height=2.181
route=[(0,1.071),(0,-.283)]
