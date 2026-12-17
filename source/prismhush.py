"""Prismhush. Rock folds and bioluminescent roots."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","dungeon"]
title="Prismhush   /   Crystal grotto"
palette.extend("201c35 373255 585578 737ba2 aea8ce d9deff 367485 50bdbd 99fff0 9558a4 e187c1 ffcc9c".split())


def curtain():
    for i in range(11):
        x=(i-5)*.274
        h=2.383+.398*sin(i*.72)
        y=.14*cos(i*1.427)
        pot(x,y,0,[(0,.241),(.536,.178),(.918,.115),(h*.713,.146),(h,.226)],18+i%3,7)
        pot(x,y-.166,h*.635,[(0,.019),(.241,.062),(.382,.114),(h*.365-.064,.138)],20+i%2,6)


def pillar():
    for j in range(7):
        a=j*pi*2/7
        h=1.489+.716*cos(a)+.41*sin(2*a)
        x,y=.352*cos(a),.352*sin(a)
        pot(x,y,0,[(0,.279),(.221,.236),(h,.206),(h+.066,.163)],17+j%3,6)
        pot(x,y,h+.062,[(0,.15),(.113,.114),(.161+.143*(j%2),.03)],25+j%2,5)
    pot(0,0,0,[(0,.253),(2.564,.223),(2.93,.05)],20,7)


def raft():
    for i in range(13):
        a=i*pi/6
        x,y=(.724*cos(a),.572*sin(a)) if i<12 else (0,0)
        pot(x,y,0,[(0,.247),(.139,.337),(.21,.281)],22+i%2,5)
        if i%2:
            pot(x,y,.199,[(0,.172),(.331,.132),(.505+.142*(i%3),.013)],24,5)
    pot(0,0,.013,[(0,.611),(.166,.632)],22,8)


def geode():
    pot(0,0,0,[(0,1.161),(.311,1.369),(.619,1.173),(.526,.952),(.176,.774)],17,12)
    pot(0,0,.369,[(0,.964),(.063,.976)],23,12)
    for j in range(21):
        a=j*2*pi/21
        x,y=1.031*cos(a),1.031*sin(a)
        h=.275+.145*(j%3)+.254*sin(a)
        pot(x,y,.478,[(0,.166),(h,.139),(h+.207,.021)],25+j%2,6)


def shelf():
    for i in range(5):
        y=(i-2)*.491
        w=1.813+.174*sin(i)
        loft([[(s*r,y+t*.2455,z) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for z,r in [(0,.579),(.14,w*.5),(.282,w*.493)]],19+i%2)
        for s in (-1,1):
            pot(s*(w*.5-.031),y,.114,[(0,.082),(.194,.063),(.289,.013)],21,5)


def roots():
    pot(0,0,0,[(0,.839),(.131,.765),(.246,.32)],16,10)
    for i in range(8):
        a=i*pi/4
        pts=[(.697*cos(a),.697*sin(a),.091),(.176*cos(a+.3),.176*sin(a+.3),.333),(.216*cos(a-.8),.216*sin(a-.8),.704),(.578*cos(a),.578*sin(a),1.09+.238*(i%3))]
        for p,q in zip(pts,pts[1:]):
            rod(p,q,.071,22,6)
        x,y,z=pts[-1]
        pot(x,y,z-.052,[(0,.063),(.149,.119),(.281,.08),(.351,.009)],24 if i%2 else 27,6)


items={
    curtain:("Fluted veil","flowstone wall",(3.107,2.436,.383),(-2.669,1.733,0,0)),
    pillar:("Fracture column","shard cluster",(.942,2.278,.913),(1.886,1.994,0,0)),
    raft:("Crystal raft","mineral island",(1.531,.314,1.342),(-2.186,-1.598,0,0)),
    geode:("Flooded geode","amethyst basin",(2.393,.743,2.393),(2.862,-.772,0,0)),
    shelf:("Calcite path","ledge crossing",(1.592,.282,2.455),[(0,y,0,0) for y in (-1.2275,1.2275)]),
    roots:("Glowroot","luminous colony",(1.223,1.467,1.222),(-2.917,.327,0,0)),
}
route=[(0,2.298),(0,-2.298)]
route_height=1.201
