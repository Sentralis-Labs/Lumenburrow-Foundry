"""Mintway. Protected urban cycle route on 4 m centers."""
title="Mintway   /   Urban connector"
from source.mesh import box,pot,rod,palette
from source.collision import box as proxy
palette.extend("202839 414e63 5e7083 91a2ab c3d4d4 21585c 218478 67c99a e8ebd2 e38133 f3b447 546c42 8ba340".split())
category="structure"
theme=["modern","urban"]


def pave():
    box(0,0,.078,4,2.8,.156,17)
    box(0,0,.173,4,2.211,.054,22)
    for s in [-1,1]:
        box(0,s*1.042,.201,4,.081,.008,24)


def divide():
    pave()
    for s in [-1,1]:
        for j in range(4):
            x=j-1.5
            box(x,s*1.257,.246,.945,.254,.18,20)
            if j%2==0:
                pot(x,s*1.257,.326,[(0,.073),(.711,.058)],25,7)
                pot(x,s*1.257,.869,[(0,.067),(.088,.066)],24,7)
    for j in range(4):
        box(-1.5+j,0,.201,.566,.054,.008,24)


def drive():
    pave()
    for s in [-1,1]:
        box(0,s*1.249,.178,4,.287,.044,18)
        for j in range(7):
            box((j-3)*.533,.797*s,.204,.301,.262,.014,24)
        for x in [-1.558,1.558]:
            rod((x,0,.207),(x+.27*s,.237,.207),.047,24)


def island():
    pave()
    for s in [-1,1]:
        box(0,s*1.254,.394,3.37,.288,.482,18)
        box(0,s*1.254,.639,3.217,.24,.045,16)
        for j in range(9):
            pot((j-4)*.355,1.255*s,.642,[(0,.126),(.156,.138),(.288+.071*(j%3),.048)],27+j%2,6)
    for j in range(3):
        box((j-1)*1.326,0,.201,.833,.055,.012,24)


def table():
    pave()
    for j in range(-2,3):
        h=.084-.028*abs(j)
        box(j*.547,0,.194+h/2,.547,2.8,h+.012,19)
        box(j*.547,0,.206+h,.262,2.167,.009,24)


def junction():
    box(0,0,.076,4,4,.152,17)
    box(0,0,.176,4,2.211,.048,22)
    for s in [-1,1]:
        box(0,1.55275*s,.176,2.211,.8945,.048,22)
        for t in [-1,1]:
            box(s*1.572,t*1.572,.234,.816,.816,.164,20)
            pot(s*1.582,t*1.582,.314,[(0,.097),(.914,.08)],26,8)
            pot(s*1.582,t*1.582,.925,[(0,.095),(.133,.094)],24,8)
            for j in range(3):
                u=.338+j*.28
                box(s*u,t*1.113,.203,.187,.123,.009,24)
                box(t*1.113,s*u,.203,.123,.187,.009,24)


def bridge():
    pave()
    for s in [-1,1]:
        y=1.23*s
        for j in range(9):
            box(.473*(j-4),y,.773,.086,.091,1.243,21)
        for h in [.433,1.367]:
            box(0,y,h,4,.14,.105,18 if h<1 else 26)


def strip(h):
    return [proxy(0,.1,0,4,.2,2.8)]+[proxy(0,.2+h/2,s*1.247,4,h,.288) for s in [-1,1]]


items={
    divide:("Flex posts","protected lane",None,(-10,0,0,0)),
    drive:("Drive crossing","white checkers",None,(-6,0,0,0)),
    island:("Planter island","green verge",None,(-2,0,0,0)),
    table:("Raised crossing","zebra table",None,(2,0,0,0)),
    junction:("Cycle junction","four way",None,(6,0,0,0)),
    bridge:("Canal span","railed link",None,(10,0,0,0)),
}
proxies={
    "divide":strip(.77),
    "drive":[proxy(0,.1,0,4,.2,2.8)],
    "island":strip(.802),
    "table":[proxy(0,.1,0,4,.2,2.8)]+[proxy(j*.547,.2+(.084-.028*abs(j))/2,0,.547,.084-.028*abs(j),2.8) for j in range(-2,3)],
    "junction":[proxy(0,.1,0,4,.2,4)]+[proxy(1.572*s,.714,1.572*t,.816,1.028,.816) for s in [-1,1] for t in [-1,1]],
    "bridge":strip(1.21),
}
route=[(-11.7,0),(11.7,0)]
route_height=1.219
