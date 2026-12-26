"""Cozy Alpaca Pasture. Three metre spans and open grazing shelter."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("322439 543439 85513e aa6640 ce8c54 ebb678 fbdca7 fff3de 285557 388b7a 76b44d bbd462 cb4254 ee7964 ffac88 939598".split())
theme=["cozy","alpaca","farm"]

title="Cozy Alpaca Pasture"
category="structure"


def post(x):
    pot(x,0,0,[(0,.134),(1.257,.122),(1.409,.043)],19,8)
    pot(x,0,1.097,[(0,.137),(.102,.137)],25,8)


def split():
    post(-1.34)
    post(1.34)
    for z in (.342,.712,1.012):
        box(0,0,z,3,.108,.144,20)


def entry():
    for s in (-1,1):
        post(1.34*s)
        post(1.021*s)
        for z in (.473,.959):
            box(1.237*s,0,z,.526,.121,.166,20)
        rod((1.34*s,0,1.23),(1.34*s,0,2.52),.092,18,7)
    box(0,0,2.312,3,.168,.233,19)
    box(0,-.108,2.384,.798,.108,.48,25)
    for x in (-.218,0,.218):
        rod((x,-.112,2.371),(x,-.207,2.371),.066,22,7)


def shelter():
    for s in (-1,1):
        for y in (-1.093,1.093):
            box(s*1.637,y,1.167,.193,.196,2.334,18)
        for j in range(6):
            box(s*1.637,0,.134+j*.25,.121,2.22,.237,19+j%2)
    for j in range(9):
        box(0,1.098,.135+j*.252,3.268,.132,.244,19+j%2)
    box(0,0,2.343,3.827,2.729,.199,24)
    for j in range(15):
        x=(j-7)*.252
        box(x,0,2.479,.243,2.692,.106,25 if j%2 else 24)
    for j in range(9):
        box((j-4)*.416,-1.351,2.269,.396,.121,.166,28 if j%2 else 22)


def hay():
    for x in (-.72,.72):
        for s in (-1,1):
            box(x,.218*s,.271,.118,.119,.542,18)
            rod((x,.142*s,.489),(x,.496*s,1.063),.071,19,6)
    box(0,0,.512,1.631,.514,.118,18)
    for s in (-1,1):
        box(0,.496*s,1.048,1.693,.115,.1,19)
        for j in range(8):
            x=(j-3.5)*.171
            rod((x,.186*s,.518),(x,.496*s,1.048),.034,20,6)
    for j in range(4):
        x=(j-1.5)*.309
        for y in (-.103,.103):
            rod((x,y,.543),(x+.072*sin(j),y*1.84,1.192+.112*cos(j)),.169,21+j%2,6)


def drink():
    for x in (-.721,.721):
        box(x,0,.147,.147,.873,.294,18)
    box(0,0,.308,1.911,.839,.112,24)
    for s in (-1,1):
        box(0,.401*s,.462,1.971,.096,.294,25)
        box(s*.934,0,.47,.104,.804,.287,25)
    box(0,0,.443,1.81,.733,.186,24)
    for x in (-.669,-.23,.538):
        box(x,-.103,.537,.207,.048,.017,23)
    rod((-.812,.284,.479),(-.812,.284,.941),.055,31,7)
    rod((-.812,.284,.915),(-.812,-.107,.915),.052,31,7)


def wool():
    pot(0,0,0,[(0,.411),(.563,.476)],19,12)
    for z in (.114,.461):
        pot(0,0,z,[(0,.493),(.086,.497)],20,12)
    for j in range(7):
        t=2*pi*j/7
        pot(.311*cos(t),.311*sin(t),.524,[(0,.146),(.143,.18),(.259,.081)],22+j%2,7)
    pot(0,0,.521,[(0,.192),(.26,.264),(.398,.146)],23,9)


items={
    split:("Split rail fence","grazing rails",(3,1.141,.196),(-3,2.727,0,0)),
    entry:("Pasture portal","entry arch",None,(0,2.727,0,0)),
    shelter:("Alpaca shelter","open shed",None,(3.648,2.727,0,0)),
    hay:("Hay cradle","fodder rack",(1.668,1.116,.862),(-3,-1.797,0,0)),
    drink:("Pasture trough","water tap",(1.939,.593,.832),(0,-1.797,0,0)),
    wool:("Fleece hamper","wool tub",(.922,.781,.922),(3,-1.797,0,0)),
}
proxies={
    "entry":[proxy(s*1.19,1.091,0,.62,2.182,.238) for s in (-1,1)]+[proxy(0,2.38,0,3,.398,.267)],
    "shelter":[proxy(s*1.637,1.123,0,.193,2.246,2.327) for s in (-1,1)]+[proxy(0,1.123,-1.098,3.081,2.246,.132),proxy(0,2.388,0,3.827,.29,2.729)],
}
route=[(-6.129,0),(6.136,0)]
