"""Wrenbrake. Coppice habitat."""
from source.mesh import box,pot,rod,palette
from math import sin,cos,pi
title="Wrenbrake   /   Green lanes"
theme=["rural","medieval"]
category="vegetation"
palette.extend("463334 775039 a17048 394638 515729 758336 a3ae48 f8de81 fff6d5 423669 8761a7 c25d43".split())


def hazel():
    pot(0,0,0,[(0,.26),(.186,.213),(.247,.191)],17,5)
    for i in range(5):
        a=2.4*i
        x,y=.473*cos(a),.473*sin(a)
        z=1.106+.144*(i%3)
        rod((.21*x,.21*y,.144),(x,y,z),.059,18)
        pot(x,y,z-.22,[(0,.119),(.225,.393),(.594,.306),(.698,.069)],20+i%3,5)
    for i in range(2):
        pot(.151*i,-.11,0,[(.192,.073),(.386,.061)],18,4)


def sloe():
    for i in range(4):
        x=-.586+.392*i
        y=.114*(-1)**i
        pot(x,y,0,[(0,.188),(.606,.398),(.952-.102*(i%2),.309),(1.242-.144*(i%2),.099)],19+i%2,4)
        rod((x,-.166,.443),(x+.199,-.393,1.137),.027,16,4)
        rod((x+.094,-.285,.778),(x-.081,-.414,.94),.021,16,4)
        for j in [i%2]:
            rod((x+.086,-.278,.75),(x+.086*j,-.371,.746+.083*j),.014,16,4)
            pot(x+.086*j,-.371,.686+.083*j,[(0,.013),(.056,.064),(.114,.021)],25+j,4)


def honey():
    for i in range(8):
        a=i*1.571
        x,y=.129*cos(a),.129*sin(a)
        tx,ty=.129*cos(a+1.571),.129*sin(a+1.571)
        z=i*.24+.034
        if not i:
            pot(x,y,0,[(0,.058),(.072,.045)],20,4)
        rod((x,y,z),(tx,ty,z+.24),.034,20)
        rod((tx,ty,z+.24),(tx+.21*(-1)**(i//2),ty-.04,z+.323),.082,21+i%2)
        if i%2:
            for s in [-1,1]:
                rod((tx,ty,z+.24),(tx+.086*s,ty-.183,z+.369),.046,23 if s==1 else 27)


def elder():
    pot(0,0,0,[(0,.117),(.917,.082)],17,5)
    for i in range(3):
        x,y=.469*cos(2.094*i),.469*sin(2.094*i)
        z=1.568+i*.194
        rod((0,0,.614),(x,y,z),.064,17)
        pot(x,y,z-.214,[(0,.172),(.293,.595),(.566,.198)],20+i%2,5)
        for j in range(2):
            u=x+.17*(j-.5)
            rod((u,y-.319,z+.14),(u,y-.444,z-.154),.027,17,3)
            pot(u,y-.444,z-.344,[(0,.037),(.132,.104),(.246,.071)],25+j,4)


def beech():
    for i in range(3):
        x=-.632+.632*i
        pot(x,0,0,[(0,.1),(.842,.054)],16,5)
        for j in range(2):
            pot(x,.089*(-1)**j,.286+j*.521,[(0,.237),(.374,.473),(.72,.317),(.895,.144)],18+(i+j)%3,5)


def garlic():
    for i in range(3):
        x,y=.135*cos(2.094*i),.135*sin(2.094*i)
        z=.286+.074*i
        pot(x,y,0,[(0,.018),(z,.012)],21,4)
        for j in range(3):
            a=j*2*pi/3+i
            rod((x,y,.046),(x+.168*cos(a),y+.168*sin(a),.181+.038*(j%2)),.044,21+j%2)
            rod((x,y,z),(x+.069*cos(a),y+.069*sin(a),z+.055),.036,24)


items={
    hazel:("Hazel stool","spring shoots",(1.067,1.341,.927),(-1.953,1.757,0,0)),
    sloe:("Blackthorn thicket","sloe thorns",(1.891,.915,.625),(1.869,.205,0,0)),
    honey:("Honeysuckle","climbing vine",None,(-1.849,-1.977,0,0)),
    elder:("Fruiting elder","berry clusters",(.357,1.459,.355),(1.875,1.992,0,0)),
    beech:("Beech bay","coppice hedge",(1.995,1.397,.79),(-1.841,-.324,0,0)),
    garlic:("Ramsons","wild garlic",None,[(1.491+.667*i,-1.246-.169*i,0,0) for i in range(3)]),
}
route=[(0,2.914),(0,-3.124)]
