"""Rushfen. A four metre marsh hut raised over the waterline."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
palette.extend("412e31 664131 875539 b5784e d39b62 edbd7d f8d493 4a5441 728052 9e9b59 c3aa58".split())
title="Rushfen   /   Marsh house"
category="structure"
theme=["rural","wetland"]
sides=(-1,1)


def piles():
    for x in (-1.67,0,1.67):
        for s in sides:
            pot(x,s*1.693,0,[(0,.149),(.926,.132)],17,8)
            pot(x,s*1.693,.597,[(0,.153),(.099,.153)],20,8)
        box(x,0,.91,.195,4,.18,16)
    for s in sides:
        for j in sides:
            rod((s*1.67,j*1.693,.693),(0,j*1.693,.128),.077,18)


def floor():
    box(0,0,.049,4,4,.098,16)
    for j in range(16):
        box(0,(j-7.5)*.25,.144,4,.239,.112,18+j%3)
    for s in sides:
        box(s*1.91,0,.142,.18,4,.112,17)


def reeds():
    for j in range(16):
        x=(j-7.5)*.121
        box(x,0,1.189,.117,.102,2.378,24+j%3)
    for h in (.156,1.117,2.214):
        box(0,0,h,2,.172,.107,18)
    for s in sides:
        box(s*.913,0,1.2,.154,.191,2.4,17)
        for j in range(3):
            box(s*.913,0,.291+j*.848,.174,.216,.067,21)


def lookout():
    for s in sides:
        box(s*.917,0,1.2,.166,.179,2.4,17)
        box(0,0,1.59+s*.533,1.843,.183,.123,20)
    for j in range(8):
        box((j-3.5)*.211,0,.536,.202,.089,1.072,18+j%2)
    for j in range(5):
        box(0,.029,1.182+j*.177,1.803,.072,.073,23)
    box(0,0,2.297,2,.157,.206,16)
    box(0,0,.174,1.947,.164,.132,20)


def stairs():
    for j in range(8):
        h=.15*(j+1)
        y=(j-3.5)*.302
        box(0,y,h-.051,1.648,.302,.102,19+j%2)
        for s in sides:
            box(s*.654,y,(h-.083)/2,.123,.198,h-.083,17)
    for s in sides:
        rod((s*.652,-1.073,.041),(s*.652,1.081,1.11),.053,16)


def thatch():
    for j in range(5):
        w=2.398-j*.329
        d=2.328-j*.41
        z=j*.191
        loft([[(x*a,y*b,h) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for a,b,h in [(w,d,z),(w,d,z+.066),(w-.408,d-.49,z+.282)]],25-j%2)
    box(0,0,1.057,1.694,.474,.167,23)
    for j in range(5):
        box((j-2)*.356,0,1.071,.072,.502,.193,20)


items={
    piles:("Stilt foundation","piles braces",None,(0,0,0,0)),
    floor:("Raised planks","deck square",(4,.2,4),(0,0,1,0)),
    reeds:("Reed panel","wall binding",(2,2.4,.184),[(-1,1.888,1.2,0),(1,1.888,1.2,0),(-1.89,1,1.2,90),(1.89,1,1.2,90)]),
    lookout:("Slatted lookout","shutter screen",(2,2.4,.171),[(-1.89,-1,1.2,90),(1.89,-1,1.2,90)]),
    stairs:("Open steps","porch stairs",None,(0,-3.208,0,0)),
    thatch:("Reed hip roof","thatch cap",(4.723,1.07,4.607),(0,0,3.6,0)),
}
proxies={
    "piles":[proxy(x,.5,0,.228,1,4) for x in (-1.67,0,1.67)],
    "stairs":[proxy(0,.075*(j+1),(3.5-j)*.302,1.648,.15*(j+1),.302) for j in range(8)],
}
route=[(0,2.514),(0,-1.235)]
route_height=2.115
