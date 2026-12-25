"""Canine Trial Station. Ground crew and scoring fixtures."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("1a2344 2a4278 305abb 5b8ad5 5dc7dd fcf4dd ffce4d e99829 e66b3c a6392d 317861 58ad7d 9cdae0 603e49 92655b c59867".split())
theme=["modern","sport","park"]
title="Canine Trial Station"
category="structure"


def timer():
    box(0,0,.074,.624,.631,.148,17)
    box(0,0,.851,.128,.13,1.579,18)
    box(0,0,1.575,1.126,.186,.589,16)
    box(0,-.093,1.575,1.063,.044,.524,17)
    for i in range(3):
        x=(i-1)*.322
        for s in (-1,1):
            box(x,-.123,1.575+.16*s,.167,.026,.031,22)
            box(x+s*.102,-.123,1.575,.031,.026,.299,22)
    for s in (-1,1):
        box(.158,-.123,1.576+s*.073,.031,.024,.033,21)


def number():
    box(0,0,.042,.519,.423,.084,17)
    loft([[(x,y,z) for y,z in [(-.184,.071),(.184,.071),(.056,.536),(-.056,.536)]] for x in (-.224,.224)],22)
    rod((.031,-.169,.141),(.031,-.085,.449),.041,16)
    rod((.031,-.094,.449),(-.084,-.101,.367),.041,16)


def shade():
    for s in (-1,1):
        for t in (-1,1):
            x,y=s*1.264,t*.922
            box(x,y,1.12,.062,.062,2.24,21)
            box(x,y,.097,.242,.218,.194,17)
            rod((x,y,1.729),(s*.769,y,2.243),.039,17)
        box(1.261*s,0,2.176,.089,1.888,.171,18)
    for i in range(8):
        x=(i-4)*.353
        for s in (-1,1):
            loft([[(u,y,z) for y,z in [(0,2.607),(1.069*s,2.114),(1.069*s,2.236),(0,2.729)]] for u in ((x,x+.353) if s>0 else (x+.353,x))],18 if i%2 else 21)


def water():
    for s in (-1,1):
        box(s*.405,0,.119,.064,.378,.238,18)
    box(0,0,.21,.933,.413,.077,17)
    for s in (-1,1):
        pot(.217*s,0,.244,[(0,.121),(.128,.183),(.141,.154),(.068,.129)],21,10)
        pot(.217*s,0,.314,[(0,.13),(.027,.146)],20,10)


def podium():
    for j,h in enumerate([.289,.482,.194]):
        x=(j-1)*.76
        box(x,0,h/2,.76,.689,h,18+j)
        box(x,0,h,.759,.732,.038,21)
        rod((x,-.336,h*.534),(x,-.376,h*.534),.082,22-j,10)
        for s in (-1,1):
            rod((x,-.361,h*.534),(x+s*.059,-.361,h*.534-.099),.022,24)


def finish():
    for s in (-1,1):
        box(1.041*s,0,.072,.392,.803,.144,17)
        box(1.041*s,0,1.242,.109,.121,2.484,18)
        for j in range(5):
            box(1.041*s,0,.39+j*.387,.113,.127,.176,21)
    box(0,0,2.341,2.196,.081,.445,24)
    for i in range(10):
        for j in range(2):
            box((i-4.5)*.211,-.041,2.236+j*.21,.211,.019,.21,16 if (i+j)%2 else 21)


items={
    timer:("Trial timer","three digits",(1.126,1.873,.631),(-2.711,3.657,0,0)),
    number:("Obstacle marker","course number",(.519,.536,.423),(-1.174,.029,0,0)),
    shade:("Handler shade","striped canvas",None,(3.671,4.222,0,0)),
    water:("Double water bowls","low stand",(.933,.385,.418),(3.063,2.782,0,0)),
    podium:("Ribbon podium","award steps",None,(-3.371,-3.811,0,0)),
    finish:("Finish gate","checks",None,(0,-3.311,0,0)),
}
proxies={
    "shade":[proxy(x,1.115,z,.124,2.23,.13) for x in (-1.264,1.264) for z in (-.922,.922)]+[proxy(0,2.406,0,2.824,.578,2.138)],
    "finish":[proxy(s*1.041,1.241,0,.136,2.482,.136) for s in (-1,1)]+[proxy(0,2.341,0,2.196,.445,.102)],
    "podium":[proxy((j-1)*.76,h/2,0,.76,h,.728) for j,h in enumerate([.308,.501,.213])],
}
route=[(0,4.419),(0,-4.347)]
