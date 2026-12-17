"""Crownclaw. Griffins of the courier roost."""
title="Crownclaw   /   Feather crags"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("222335 353856 545977 8086a4 a6b6c6 d5dfdb fff3d9 6d3c39 a96941 d09956 ffd277 b83c45 296973 60334b 88cecd".split())
theme=["fantasy","mountain"]
category="animal"


def plume(x,y,z,w,d,h,c):
    loft([[(x+r*w*cos(j*pi/3),y+r*d*sin(j*pi/3),z+t*h) for j in range(6)]
          for r,t in [(.469,-1),(1,-.147),(.897,.541),(.387,1)]],c)


def eagle(y,z,c,crest=False):
    plume(0,y,z,.264,.282,.243,c)
    for s in [-1,1]:
        rod((s*.136,y+.016,z+.097),(s*.246,y+.122,z+.389),.087,c,5)
        plume(s*.173,y-.18,z+.036,.057,.064,.073,16)
        box(s*.182,y-.236,z+.047,.026,.026,.034,26)
        rod((s*.091,y-.246,z+.083),(s*.218,y-.16,z+.146),.05,c,5)
        if crest:rod((s*.074,y,z+.119),(s*.063,y+.356,z+.441),.057,27,5)
    loft([[(r*cos(j*pi/3),y+t+r*.86*sin(j*pi/3),z+h) for j in range(6)]
          for h,t,r in [(-.228,-.422,.016),(-.06,-.325,.157),(.067,-.246,.094)]],26)


def folded(y,z,c):
    for s in [-1,1]:
        plume(s*.336,y,z,.176,.469,.268,c)
        for i in range(4):
            a=(s*.404,y+.04,z+.169-.077*i)
            b=(s*.412,y+.893-i*.089,z-.126-.059*i)
            rod(a,b,.084,c+i%2,5)


def paws(y,z):
    for s in [-1,1]:
        x=s*.193
        rod((x,y,z),(x,y-.107,.093),.078,25,6)
        box(x,y-.143,.062,.156,.183,.124,25)
        for t in [-1,1]:
            rod((x+t*.047,y-.145,.066),(x+t*.069,y-.317,.039),.036,16)


def stand(c,y,z):
    plume(0,0,.705,.401,.744,.336,24)
    plume(0,-.417,.768,.358,.324,.416,c)
    rod((0,-.429,.778),(0,y,z),.207,c,7)
    eagle(y,z,c,z>1.35)
    paws(-.432,.681)
    for s in [-1,1]:
        plume(.225*s,.361,.52,.201,.246,.281,24)
        rod((s*.229,.47,.516),(s*.249,.561,.127),.101,24,6)
        box(.249*s,.492,.074,.195,.304,.148,23)
    rod((0,.506,.67),(.237,1.083,.516),.061,24,6)
    rod((.237,1.083,.516),(.418,1.241,.781),.048,24,5)
    plume(.431,1.254,.797,.092,.103,.146,23)


def guardian():
    stand(22,-.601,1.221)
    for s in [-1,1]:
        rod((s*.213,-.286,.852),(s*.783,-.132,1.468),.188,18,6)
        rod((s*.764,-.136,1.433),(s*1.644,-.057,1.564),.144,19,6)
        for j in range(6):
            x=.718+j*.165
            rod((x*s,-.083,1.412+.026*j),((x+.194+.092*j)*s,.559+.018*j,1.013+.136*j),.146,17+j%3,5)


def fisher():
    plume(0,.144,.473,.362,.657,.322,18)
    folded(.105,.597,19)
    rod((0,-.147,.511),(0,-.734,.386),.208,21,6)
    eagle(-.776,.374,21)
    paws(-.347,.454)
    for s in [-1,1]:
        rod((s*.204,.418,.467),(s*.251,.562,.117),.112,18,6)
        box(s*.251,.512,.086,.217,.28,.172,17)
    rod((0,.656,.494),(.046,1.189,.784),.073,18)
    plume(.061,1.212,.804,.122,.123,.119,16)


def watch():
    plume(0,.072,.468,.425,.459,.421,18)
    plume(0,-.057,.945,.351,.367,.601,20)
    eagle(-.143,1.534,21)
    paws(-.188,.863)
    folded(.137,.866,17)
    for s in [-1,1]:
        plume(s*.257,.116,.21,.231,.326,.21,18)
    rod((0,.203,.246),(-.398,.617,.099),.072,17)


def carrier():
    stand(21,-.547,1.417)
    folded(.087,.85,28)
    box(0,.083,1.149,.598,.514,.197,23)
    for x in [-.201,.201]:box(x,.083,1.182,.062,.527,.222,26)
    box(0,-.193,1.182,.107,.086,.113,27)


def chick():
    plume(0,.084,.277,.293,.313,.277,25)
    eagle(-.049,.657,22)
    paws(-.026,.229)
    for s in [-1,1]:
        plume(.267*s,.097,.353,.113,.248,.175,21)


def brood():
    plume(0,0,.413,.481,.669,.413,24)
    plume(0,-.424,.601,.298,.332,.373,22)
    eagle(-.609,.941,22)
    folded(.152,.528,18)
    for s in [-1,1]:
        plume(s*.331,-.633,.202,.176,.172,.202,21)
        box(s*.303,-.49,.13,.104,.241,.135,25)


items={
    guardian:("Crag guardian","spread wings",None,(-3.596,2.001,0,0)),
    fisher:("River hunter","low crouch",None,(0,2.001,0,-21)),
    watch:("Perched sentinel","raised neck",None,(3.172,2.001,0,-15)),
    carrier:("Crested courier","mail pack",None,(-3.513,-1.924,0,-25)),
    chick:("Downy chick","stub wings",None,(0,-1.924,0,0)),
    brood:("Nesting griffin","paired eggs",None,(3.172,-1.924,0,7)),
}
route=[(-6,0),(6,0)]
