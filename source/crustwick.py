"""Crustwick. A village bakery front with striped linen and a bread sign."""
from math import sin,cos,tau
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
category="structure"
theme=["medieval","village"]
title="Crustwick   /   Village bakery"
palette.extend("362531 603734 854330 a75b35 cf7c3f edaa54 ffdd8b f3ddb7 bfab90 914044 bd5141 315762 508483".split())
sides=(-1,1)


def window():
    for s in sides:
        box(.943*s,0,1.5,.114,.292,3,17)
    box(0,0,.441,1.791,.207,.882,23)
    box(0,0,2.701,1.792,.212,.598,23)
    for j in range(4):
        box(0,0,.257+j*.171,1.781,.224,.144,18+j%2)
    box(0,.061,1.634,1.778,.107,1.581,27)
    for j in range(5):
        box((j-2)*.32,-.022,1.64,.047,.11,1.503,20)
    for z in (.928,1.819,2.35):
        box(0,-.024,z,1.819,.129,.083,18)
    box(0,-.183,.924,1.943,.585,.134,17)
    for s in sides:
        rod((s*.732,-.106,.531),(s*.732,-.402,.917),.061,18)


def hatch():
    box(0,0,1.48,1.491,.216,2.96,23)
    for s in sides:
        box(.691*s,0,1.5,.118,.309,3,17)
        box(.533*s,-.127,1.04,.103,.124,1.554,18)
    for z in (.311,1.731,2.791):
        box(0,-.099,z,1.362,.135,.136,17)
    for i in range(6):
        box((i-2.5)*.156,-.141,1.032,.148,.111,1.29,19 if i%2 else 20)
    for z in (.531,1.516):
        box(-.271,-.207,z,.593,.048,.089,16)
    box(.34,-.212,.945,.079,.062,.268,16)
    for j in range(3):
        rod((0,-.111,1.948),(.26*(j-1),-.143,2.571),.041,21,6)


def door():
    for s in sides:
        box(.743*s,0,1.5,.314,.308,3,17)
        box(.743*s,0,.249,.314,.427,.498,24)
        box(.609*s,-.169,1.261,.055,.091,1.537,20)
    box(0,0,2.582,1.213,.244,.728,23)
    box(0,-.032,2.204,1.795,.358,.179,18)
    box(0,0,2.897,1.493,.327,.237,17)
    for k in range(3):
        rod(((k-1)*.291,-.117,2.537),((k-1)*.291,-.159,2.537),.083,21,8)


def blind():
    for i in range(9):
        x=(i-4)*.214
        c=26 if i%2==0 else 23
        loft([[(u,y,z) for y,z in [(-.917,.173),(.014,.572),(.014,.642),(-.917,.243)]]
              for u in (x-.107,x+.107)],c)
        box(x,-.902,.094,.214,.041,.188,c)
    for s in sides:
        rod((s*.823,0,.058),(s*.823,-.814,.222),.049,17,6)


def sign():
    box(0,0,.837,1.184,.103,.089,16)
    for s in sides:
        x=.193*s
        rod((x,0,.841),(x,0,.543),.021,16,6)
    pts=[(-.284,.039),(.147,.296),(.289,.513),(.412,.542),(.503,.407),
         (.464,.205),(.246,.077),(0,.039),(-.246,.077),(-.464,.205),
         (-.503,.407),(-.412,.542),(-.289,.513),(-.147,.296),(.284,.039)]
    for j,((x,z),(u,w)) in enumerate(zip(pts,pts[1:])):
        rod((x,-.074 if j==0 else (-.032 if j==13 else .004),z+.041),(u,-.074 if j==0 else (-.032 if j==13 else .004),w+.041),.079,21 if j not in (0,13) else 20,8)
    for x,z in pts[1:-1]:
        pot(x,.002,z-.019,[(0,.044),(.062,.082),(.131,.046)],21,8)
    box(0,.007,.026,.074,.095,.052,21)


def shelf():
    for s in sides:
        box(.704*s,0,.397,.084,.394,.794,17)
    for z in (.172,.474,.785):
        box(0,0,z,1.496,.421,.067,19)
        box(0,-.209,z+.044,1.523,.049,.119,18)
        for i in range(5):
            x=(i-2)*.261
            pot(x,0,z+.032,[(0,.083),(.074,.125),(.142,.086)],20 if z<.3 else 21,8)
            box(x,0,z+.172,.032,.134,.018,22)


items={
    door:("Door surround","open entrance",None,(0,0,0,0)),
    window:("Bakery window","shop display",(2,3,.259),(-1.9,0,0,0)),
    hatch:("Flour hatch","delivery shutter",(1.5,3,.259),(1.65,0,0,0)),
    blind:("Striped blind","linen awning",None,(-1.9,-.134,2.344,0)),
    sign:("Pretzel sign","hanging bread",None,(1.65,-.296,1.917,0)),
    shelf:("Bread shelf","loaf stand",(1.492,.863,.43),(-1.9,-.734,0,0)),
}
proxies={"door":[proxy(.743*s,1.5,0,.314,3,.317) for s in sides]+
                [proxy(0,2.556,0,1.172,.888,.33)]}
route=[(0,1.531),(0,-1.263)]
