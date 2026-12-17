"""Hillfold. Low garden terraces on a two-meter grid."""
from source.mesh import box, rod, loft, pot, palette
from source.collision import box as proxy

palette.extend("686765 8a8071 b9a787 7b8b4f 576548 97835e".split())
category = "structure"
title = "Hillfold   /   Terraces"
sides=(-1,1)


def wall():
    box(0,.047,.356,2,1.904,.712,21)
    for j in range(3):
        for k in range(4):
            x=(k-1.5)*.5
            box(x,-.866,.12+.24*j,.49,.251,.234,16+(j+k)%3)
    box(0,0,.756,2,2,.088,19)
    for i in sides:
        for k in range(3):
            pot(i*(.304+.266*k),-.776,.8,[(0,.093),(.075,.033)],20,5)


def corner():
    box(.067,.067,.346,1.86,1.86,.692,21)
    for j in range(3):
        z=.123+.242*j
        box(-.844,-.844,z,.312,.312,.238,18)
        for k in range(4):
            t=-.466+k*.419
            box(t,-.864,z,.409,.268,.221,16+(j+k)%2)
            box(-.864,t,z,.268,.409,.221,16+(j+k)%2)
    box(0,0,.763,2,2,.074,19)
    for j in range(2):
        for k in range(4):
            box(-.862 if j else -.638+k*.462,-.862 if not j else -.638+k*.462,.803,.263,.269,.012,18)


def steps():
    for i in range(5):
        h=.16*(i+1)
        y=-.8+i*.4
        box(0,y,(h-.069)/2,1.938,.398,h-.069,16)
        for j in sides:
            box(j*.499,y,h-.035,.994,.398,.07,17 if (i+j)%3 else 18)


def ramp():
    for x,w,c in [(0,.748,21),(-.869,.128,17),(.869,.128,17)]:
        loft([[(x+i*w,y,h) for i,y,h in [(-1,-1,z),(1,-1,z),(1,1,.8 if z else 0),(-1,1,.8 if z else 0)]]
              for z in (0,.012)],c)
    for j in range(6):
        y=-.84+j*.327
        rod((-.737,y,.405+.394*y),(.737,y,.405+.394*y),.024,18)


def crest():
    for j in range(3):
        box((j-1)*.662,0,.09,.65,.312,.18,17+j%2)
        box((j-1)*.662,0,.195,.635,.382,.03,18)


def drain():
    for i in sides:
        box(i*.624,0,.37,.751,2,.74,16)
        box(i*.624,0,.77,.751,2,.06,19)
        for j in range(4):
            box(i*.265,(j-1.5)*.5,.681,.103,.482,.247,18)
    box(0,.4,.132,.514,1.2,.264,17)
    loft([[(i*.236,y,z) for i,y,z in [(-1,-1,.036+h),(1,-1,.036+h),(1,1,.713+h),(-1,1,.713+h)]]
          for h in (0,.055)],6)
    for j in range(5):
        y=-.731+j*.36
        box(0,y,.445+.3385*y,.403,.071,.066,7)


items = {
    wall: ("Retaining wall","masonry fieldstone grass",(2,.8,2),[(x,1,0,0) for x in (0,2)]),
    corner: ("Terrace corner","embankment edge",(2,.8,2),(-2,1,0,0)),
    steps: ("Fieldstone steps","stair approach",None,(0,-1,0,0)),
    ramp: ("Garden ramp","cart slope",None,(2,-1,0,0)),
    crest: ("Coping stones","edge cap",(1.99,.21,.35),(-2,.229,.8,0)),
    drain: ("Stone chute","drainage channel",None,(-2,-1,0,0)),
}
proxies = {
    "steps":[proxy(0,.08*(j+1),.8-.4*j,2,.16*(j+1),.4) for j in range(5)],
    "ramp":[proxy(0,.025*(j+1),.9375-.125*j,2,.05*(j+1),.125) for j in range(16)],
    "drain":[proxy(i*.624,.4,0,.75,.8,2) for i in sides],
}
route_height = 1.718
route = [(-2.666,-1.11),(2.66,-1.11)]
