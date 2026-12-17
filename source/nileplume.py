"""Nileplume. Papyrus and nesting platforms."""
title="Nileplume   /   Reed islands"
from source.mesh import pot,loft,rod,box,palette
from math import cos,sin,pi
palette.extend("244737 41714a 619651 a1c655 cadd77 f0dc89 c57480 f2a9a7 ffe5ba ffa43d 745239 a96f37 d49741 54718c cddee6 fdf7dc".split())
theme=["river","ancient"]
category="vegetation"


def papyrus():
    for x,y,h in [(-.21,.141,1.771),(.254,.117,2.123),(.028,-.164,1.226)]:
        rod((0,0,.019),(x,y,h),.037,17)
        pot(x,y,h-.107,[(0,.034),(.133,.284),(.223,.105)],18,6)
        for j in range(4):
            a=j*pi/2+h
            rod((x,y,h),(x+.386*cos(a),y+.386*sin(a),h+.221),.052,19+j%2,3)
    pot(0,0,0,[(0,.138),(.331,.081)],16,6)


def lotus():
    pot(0,0,0,[(0,.449),(.041,.463)],17,8)
    for j in range(8):
        a=j*pi/4
        def ring(r,w,z):
            return [((r+u*w)*cos(a)-v*w*sin(a),(r+u*w)*sin(a)+v*w*cos(a),z) for u,v in [(-.39,0),(0,-1),(.39,0),(0,1)]]
        loft([ring(.038,.043,.032),ring(.146,.114,.159),ring(.257,.011,.209+.137*(j%2))],22+j%2)
    pot(0,0,.039,[(0,.041),(.203,.111),(.266,.061)],25,7)


def floatleaf():
    pot(0,0,0,[(0,.079),(.053,.109)],16,6)
    for j in range(12):
        a=j*2.4
        r=.456-.024*j
        def leaf(t,w,z):
            return [(t*r*cos(a)-u*w*sin(a),t*r*sin(a)+u*w*cos(a),z+v*.029) for u,v in [(1,0),(0,1),(-1,0),(0,-1)]]
        loft([leaf(.03,.026,.032),leaf(.74,r*.389,.071+.013*j),leaf(1,r*.171,.065+.021*j)],17+j%4)


def rush():
    pot(0,0,0,[(0,.166),(.106,.146)],16,7)
    for x,y,h in [(-.233,-.115,.962),(.082,.172,1.431),(.239,-.175,1.169)]:
        rod((0,0,.047),(x,y,h),.026,18)
        pot(x,y,h-.083,[(0,.051),(.256,.064),(.302,.031)],26,5)
        rod((x,y,h+.188),(x,y,h+.337),.013,28,3)
    for j in range(7):
        a=j*2.399
        rod((0,0,.056),(.497*cos(a),.497*sin(a),.54+.223*sin(j*4)),.053,17+j%3)

def island():
    pot(0,0,0,[(0,.887),(.169,.79),(.278,.611)],26,9)
    pot(0,0,.259,[(0,.663),(.064,.632)],18,9)
    pot(0,0,.318,[(0,.296),(.168,.49)],27,8)
    for j in range(8):
        a=j*pi/4
        rod((.458*cos(a),.458*sin(a),.476),(.53*cos(a+.98),.53*sin(a+.98),.543),.077,26+j%3)
    for x,y in [(-.131,-.077),(.088,-.109),(.018,.131)]:
        pot(x,y,.468,[(0,.057),(.111,.101),(.216,.044)],30,5)


def heron():
    for s in [-1,1]:
        x=.088*s
        rod((x,0,.022),(x,.056,.442),.021,26,5)
        rod((x,.056,.442),(x,-.071,.779),.029,26,5)
        box(x,-.061,.013,.067,.189,.026,25)
        for t in [-1,1]:
            rod((x,-.091,.023),(x+.081*t,-.226,.018),.017,25)
    loft([[(.212*r*cos(j*pi/4),y+.379*r*sin(j*pi/4),z) for j in range(8)] for z,r,y in [(.613,.289,0),(.82,1,0),(1.026,.398,-.122)]],30)
    for s in [-1,1]:
        rod((.139*s,-.183,.911),(.107*s,.456,.768),.11,29,6)
        rod((.161*s,.218,.794),(.092*s,.536,.717),.073,16,5)
    for a,b in [((0,-.23,.816),(0,-.392,1.12)),((0,-.41,1.06),(0,-.218,1.347)),((0,-.237,1.3),(0,-.364,1.536))]:
        rod(a,b,.072,31,7)
    rod((0,-.186,1.517),(0,-.452,1.553),.11,31,8)
    rod((0,-.305,1.59),(0,.038,1.486),.044,16,5)
    loft([[(r*cos(j*pi/2),y,z+r*sin(j*pi/2)) for j in range(4)] for y,z,r in [(-.406,1.538,.061),(-.812,1.486,.006)]],25)
    for s in [-1,1]:
        rod((.088*s,-.381,1.571),(.117*s,-.381,1.571),.033,16,6)


categories={"heron":"animal"}
items={
    papyrus:("Sun papyrus","reed fans",None,(-1.577,.648,0,0)),
    lotus:("Dawn lotus","water blossom",None,(-1.641,-.863,0,0)),
    floatleaf:("Floating rosette","water greens",None,(-.355,-1.109,0,0)),
    rush:("Reedmace","marsh tails",None,(1.89,.664,0,0)),
    island:("Nest islet","reed eggs",(1.218,.374,1.196),(.251,.637,0,0)),
    heron:("Delta heron","wader bird",None,(1.298,-.614,0,-46)),
}
route=[(-2.411,2.063),(2.414,2.063)]
