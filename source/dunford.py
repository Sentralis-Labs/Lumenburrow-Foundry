"""Dunford. A stone ford for a woodland trail."""
from source.mesh import palette,rod,pot,box,loft
palette.extend("454153 565360 7a7272 99867c c6aa8b e4c99e 3d726e 61aa97 94cead 813e30 a36743 525e40".split())
category="structure"
theme=["rural","forest"]
title="Dunford   /   River crossing"
sides=(-1,1)


def bed():
    box(0,0,.074,5.864,4.2,.148,22)
    for j in range(16):
        y=(j-7.5)*.245
        for s in sides:
            x=s*(1.216+.311*(j*7%5))
            box(x,y,.151,.343+.084*(j%3),.046,.01,23+j%2)
            if j%3==0:
                pot(x+s*.276,y,.123,[(0,.187),(.112,.127),(.154,.066)],16+j%2,6)


def slab():
    ring=[(-.718,-.283),(.68,-.283),(.821,-.144),(.804,.179),(.643,.283),(-.641,.283),(-.83,.115),(-.825,-.157)]
    loft([[(x*r,y*r,z) for x,y in ring] for r,z in [(1,0),(1,.13),(.919,.172)]],19)
    for s in sides:
        box(.523*s,.019,.174,.173,.068,.004,20)


def apron():
    box(0,0,.139,3.872,1.582,.278,17)
    for j in range(6):
        box((j-2.5)*.642,0,.302,.637,1.582,.048,19+j%2)
    for s in sides:
        box(1.703*s,0,.392,.297,1.581,.133,18)
        pot(s*1.72,-.441,.448,[(0,.172),(.08,.148),(.147,.051)],27,6)


def rail():
    for j in range(4):
        y=(j-1.5)*1.238
        box(0,y,.571,.122,.128,1.142,25)
        box(0,y,1.029,.16,.157,.114,21)
        pot(0,y,0,[(0,.191),(.229,.129)],17,7)
    for z in (.556,.929):
        box(.084,0,z,.083,4.114,.103,26)


def gauge():
    pot(0,0,0,[(0,.241),(.213,.19),(.273,.142)],18,8)
    box(0,0,.967,.212,.15,1.681,21)
    for j in range(12):
        x=.041 if j%3 else 0
        box(x,-.084,.448+j*.11,.097 if x else .199,.023,.051,25)
    box(0,0,1.829,.304,.249,.096,26)


def marker():
    box(0,0,.164,.563,.481,.328,17)
    box(0,0,.817,.21,.163,1.443,25)
    box(0,0,1.371,.954,.122,.512,26)
    box(0,-.072,1.352,.338,.056,.149,21)
    for s in sides:
        box(.138*s,-.072,1.277,.067,.051,.191,21)
    rod((.126,-.081,1.363),(.247,-.081,1.511),.064,21)
    box(.291,-.082,1.488,.17,.061,.083,21)
    box(-.04,-.107,1.454,.148,.027,.127,25)


items={
    bed:("Shallow stream","water bed",None,(0,0,0,0)),
    slab:("Ford slab","stone crossing",(1.517,.172,.6),[(0,.6*j,.154,0) for j in range(-3,4)]),
    apron:("Bank apron","approach paving",(3.872,.326,1.582),[(0,2.891*s,0,0) for s in sides]),
    rail:("Guide rail","timber ford",(.164,1.114,4.083),(-1.021,0,0,0)),
    gauge:("Depth gauge","level marks",(.267,1.783,.227),(1.338,-1.509,0,14)),
    marker:("Packhorse marker","trail sign",(.456,1.52,.353),(-1.107,-3.046,0,17)),
}
route=[(0,3.441),(0,-3.441)]
route_height=1.236
