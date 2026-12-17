"""Mistpipe. Limestone hot springs deep below ground."""
title="Mistpipe   /   Geothermal hollows"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("212034 3a3144 564256 855452 ad7859 dfac6b f6d895 136575 18a4a3 56d7bb baf3d5 ca6627 f6b537 fbe46b".split())
category="structure"
theme=["cave","fantasy"]


def cauldron():
    for s in [-1,1]:
        x,y=1.071*s,.317*s
        pot(x,y,0,[(0,1.261),(.196,1.405),(.39,1.241),(.471,1.185),(.382,1.003),(.313,1.015)],19,11)
        pot(x,y,.303,[(0,1.087),(.074,1.044)],24,11)
        for i in range(6):
            a=.928*i
            pot(x+s*.919*sin(a),y+.984*cos(a),.248,[(0,.196),(.177,.229),(.316,.117)],20+i%3,6)
        for i in range(9):
            a,b=i*pi/6,(i+1)*pi/6
            rod((x+.68*cos(a),y+.49*sin(a),.383),(x+.68*cos(b),y+.49*sin(b),.383),.026,25)
        for j in range(6 if s==1 else 4):
            z=.391+j*.281
            x1=x+.197*s*sin(j*1.816)
            x2=x+.197*s*sin((j+1)*1.816)
            rod((x1,y,z),(x2,y,z+.281),.038+.015*j,26,5)
    box(0,0,.213,.727,.436,.324,24)


def shelves():
    loft([[(x+r*cos(t),y+r*sin(t),h) for t in (i*pi/4 for i in range(8))] for x,y,r,h in [(0,0,.863,0),(.037,.137,.766,1.811),(-.429,.381,.511,3.089)]],18)
    for j in range(7):
        a=j*1.773
        x,y=.749*cos(a)-.042*j,.752*sin(a)+.037*j
        z=.342+j*.352
        pot(x,y,z,[(0,.361),(.14,.891),(.204,.917),(.271,.686)],20+j%3,10)
        for i in range(4):
            t=a+(i-1.5)*.463
            pot(x+.817*cos(t),y+.817*sin(t),z+.042,[(0,.042),(.116,.098),(.164,.067)],22,5)


def pipe():
    for j in range(3):
        a=j*2*pi/3
        x,y=.478*cos(a),.478*sin(a)
        h=[2.934,1.901,1.293][j]
        pot(x,y,0,[(0,.561),(.469,.412),(h-.366,.236),(h,.432),(h+.103,.383),(h+.049,.227),(h-.25,.129)],17+j,9)
        pot(x,y,h-.244,[(0,.128),(.267,.186)],23,9)
        for k in range(6):
            t=k*pi/3
            rod((x+.287*cos(t),y+.287*sin(t),h-.139),(x+.347*cos(t),y+.347*sin(t),h+.12),.062,24+j,5)
        for k in range(3):
            z=.46+(h-.494)*k/4
            pot(x,y,z,[(0,.402-.043*k),(.095,.439-.042*k),(.151,.386-.042*k)],19+k,9)


def sulfur():
    pot(0,0,0,[(0,1.097),(.253,1.278),(.484,.854)],17,9)
    for j in range(8):
        a=j*pi*.25
        x,y=cos(a),sin(a)
        h=.871+.25*sin(7*a)
        for k in range(3):
            b=a+.066*(k-1)
            rod((.447*x,.447*y,.378),((1.177-.174*k)*cos(b),(1.177-.174*k)*sin(b),h+.197*k),.166,27+k,5)
    pot(0,0,.349,[(0,.369),(.849,.429),(1.346,.081)],28,7)


def bubbler():
    for j in range(7):
        a=j*pi/3
        x,y=(.544*cos(a),.544*sin(a)) if j else (0,0)
        h=.226+(j*7%5)*.095
        pot(x,y,0,[(0,.362),(.141,.329),(h,.266),(h+.046,.177),(h-.056,.087)],18+j%2,8)
        pot(x,y,h-.049,[(0,.119),(.094,.155),(.173,.108),(.207,.038)],24+j%3,8)
    for j in range(6):
        pot(.173*sin(j),.214*cos(j),.643+j*.141,[(0,.059),(.083,.101),(.163,.036)],25+j%2,6)


def arch():
    for s in [-1,1]:
        pot(2.208*s,0,0,[(0,1.057),(.498,1.183),(1.688,.733),(2.439,.957),(2.916,.679)],18,8)
        for j in range(4):
            pot(2.179*s,.079,.182+j*.551,[(0,.966-j*.059),(.131,1.073-j*.081)],19+j%2,8)
    loft([[(x,w*y,z+h) for y,h in [(-.926,0),(.877,0),(1,.431),(.362,.953),(-.941,.673)]] for x,w,z in [(-2.556,.617,2.327),(-1.386,1.086,2.096),(-.284,.894,2.672),(1.096,.764,2.239),(2.531,.709,2.481)]],18)
    for j in range(9):
        x=(j-4)*.477
        pot(x,-.4,2.506+.187*sin(4*j),[(0,.16),(.764,.379),(.93,.162)],19+j%2,6)
        pot(x,-.809,2.926+.113*sin(j),[(0,.09),(.128,.137),(.234,.037)],25+j%2,6)


items={
    cauldron:("Twin hot wells","steaming basin",None,(-4.6,.162,0,0)),
    shelves:("Calcite column","travertine shelves",(1.351,2.946,1.318),(3.994,.372,0,0)),
    pipe:("Chimney cluster","deep vents",(1.417,1.583,1.386),(5.414,2.419,0,0)),
    sulfur:("Sulfur rosette","gold crystal",(1.87,.845,1.918),(-3.104,-2.306,0,0)),
    bubbler:("Bubble colony","fizzing rock",None,(2.914,-2.397,0,0)),
    arch:("Dripstone span","cave gateway",None,(0,3.288,0,0)),
}
proxies={"arch":[proxy(2.208*s,1.187,0,1.918,2.374,1.713) for s in [-1,1]]+[proxy(0,2.938,0,4.534,.727,1.421)],
         "cauldron":[proxy(s*1.071,.207,-s*.317,1.93,.414,2.186) for s in [-1,1]]}
route=[(0,3),(0,-5)]
