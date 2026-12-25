"""Walnutrise. Shopkeeper's timber stair."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
palette.extend("392c36 533135 673731 844731 9d5739 b66c42 ce8a55 e5b66f f4d794 aa4042 883640 345d57".split())
category="structure"
theme=["medieval","interior"]
title="Walnutrise   /   Merchant stair"
sides=(-1,1)


def flight():
    for j in range(15):
        z=(j+1)*.18
        y=(j-7)*.28
        box(0,y,z-.037,1.598,.28,.074,20+j%2)
        box(0,y-.103,z-.091,1.491,.064,.178,18)
        box(0,y,z+.004,.681,.278,.008,26)
        for s in sides:
            box(s*.306,y,z+.009,.024,.278,.007,23)
    for s in sides:
        x=s*.712
        loft([[(x+a,y,z+h) for a,h in [(-.066,-.216),(.066,-.216),(.066,.051),(-.066,.051)]]
              for y,z in [(-2.041,.216),(2.073,2.636)]][::-1],18)


def landing():
    for s in sides:
        x=s*.712
        for t in sides:
            box(x,.706*t,1.274,.158,.158,2.548,18)
        box(x,0,2.529,.177,1.596,.184,19)
    for j in range(6):
        p=(j-2.5)*.28
        box(p,.724,3.126,.068,.073,.912,19)
        if j<5:
            box(-.724,p,3.126,.073,.068,.912,19)
    box(0,.724,3.573,1.593,.127,.121,18)
    box(-.724,0,3.573,.127,1.593,.121,18)
    box(0,0,2.581,1.6,1.6,.167,19)
    box(0,0,2.679,1.6,1.6,.042,21)
    box(0,-.218,2.706,.681,1.164,.012,26)
    box(.563,0,2.706,.474,.68,.012,26)


def closet():
    for i in range(5):
        y=(i-2)*.28
        h=1.627+i*.162
        box(0,y,h/2,1.153,.28,h,18)
        box(.588,y,h*.49,.044,.213,h-.24,20)
        box(.618,y,h*.49,.037,.164,h-.38,19)
    for s in sides:
        rod((.625,s*.221,.901),(.726,s*.221,.901),.046,23,7)
    for z in (.192,1.432):
        box(.621,0,z,.047,1.376,.066,17)


def rail():
    for j in range(15):
        y=(j-7)*.28
        z=j*.18
        pot(0,y,z,[(0,.057),(.309,.051),(.399,.083),(.497,.052),(.699,.029),(.864,.046),(1.146,.039)],20,6)
    rod((0,-2.061,1.046),(0,2.084,3.711),.091,18,6)


def gallery():
    for s in sides:
        for t in sides:
            box(1.078*s,.682*t,1.245,.164,.174,2.49,18)
        box(.999*s,0,2.473,.204,1.565,.245,19)
        for j in range(9):
            box(.274*(j-4),s*.727,3.129,.067,.068,.969,19)
        box(0,s*.727,3.573,2.39,.127,.121,18)
        box(0,s*.727,2.538,2.394,.152,.184,17)
    for j in range(10):
        box((j-4.5)*.24,0,2.648,.238,1.6,.104,21-j%2)
    box(0,0,2.706,2.4,.68,.012,26)


def newel():
    box(0,0,.176,.196,.196,.352,18)
    pot(0,0,.343,[(0,.109),(.097,.113),(.163,.066),(.543,.071),(.597,.116),
                  (.678,.108),(.693,.074),(.788,.134),(.886,.049)],20,8)
    pot(0,0,.914,[(0,.12),(.047,.127)],23,8)


items={
    flight:("Runner stair","carpet treads",None,(0,-2.1,0,0)),
    landing:("Quarter landing","carpet turn",None,(0,.8,0,0)),
    closet:("Understair cupboard","panels brass",(1.164,1.843,1.38),(0,-.84,0,0)),
    rail:("Carved balustrade","turned spindle",None,[(s*.714,-2.1,0,0) for s in sides]),
    gallery:("Merchant balcony","upper gallery",None,(2,.8,0,0)),
    newel:("Finial post","carved end",(.201,1.152,.197),[(s*.711,-4.242,0,0) for s in sides]),
}
proxies={
    "flight":[proxy(0,.18*(j+1)-.074,(7-j)*.28,1.6,.148,.28) for j in range(15)],
    "rail":[proxy(0,j*.54+.719,(6-3*j)*.28,.114,1.214,.84) for j in range(5)],
    "landing":[proxy(0,2.602,0,1.6,.196,1.6),proxy(-.724,3.14,0,.12,.88,1.6),proxy(0,3.14,-.724,1.6,.88,.12)]+[proxy(.711*s,1.24,.706*t,.16,2.48,.159) for s in sides for t in sides],
    "gallery":[proxy(0,2.576,0,2.4,.248,1.6)]+[proxy(0,3.14,.727*t,2.4,.88,.118) for t in sides]+
              [proxy(s*1.078,1.194,t*.682,.166,2.388,.176) for s in sides for t in sides],
}
route=[(0,-.8),(2.862,-.8)]
route_height=3.631
