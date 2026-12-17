"""Deckfix. Skate workshop displays."""
title="Deckfix   /   Board repair"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("211c32 303146 47415a 5c5874 827a87 a6a3ae c6c7c6 efe5cc 14625e 24a393 aada59 ff993f dc5041 723c5b b95975".split())
category="structure"
theme=["modern","urban"]


def board(x,y,z,c):
    box(x,y,z+.142,.724,.217,.031,c)
    for s in [-1,1]:
        rod((x+s*.244,y-.109,z+.053),(x+s*.244,y+.109,z+.053),.013,19,6)
        box(x+s*.244,y,z+.092,.081,.093,.077,18)
        for t in [-1,1]:
            rod((x+s*.244,y+t*.069,z+.053),(x+s*.244,y+t*.118,z+.053),.0548,23,12)
        poly=[(x+s*.348,y-.107,z+.127),(x+s*.447,y-.107,z+.159),(x+s*.447,y+.107,z+.159),(x+s*.348,y+.107,z+.127)]
        loft([poly[::s],[(a,b,h+.031) for a,b,h in poly[::s]]],c)


def rack():
    for s in [-1,1]:
        box(s*.506,0,.054,.231,.718,.108,17)
        box(s*.506,.136,.9,.084,.099,1.738,18)
    for i,c in enumerate([26,25,28,30]):
        z=.272+i*.398
        box(0,-.037,z,1.199,.453,.069,19)
        board(0,-.073,z+.035,c)


def skates():
    for i in [-1,1]:
        x,y=.168*i,.089*i
        for s in [-1,1]:
            for t in [-1,1]:
                rod((x+t*.057,y+s*.144,.066),(x+t*.119,y+s*.144,.066),.068329,27,12)
        box(x,y,.159,.174,.431,.074,16)
        box(x,y,.273,.203,.437,.167,23)
        box(x,y+.102,.408,.202,.224,.329,25)
        box(x,y+.102,.566,.214,.231,.081,17)
        for j in range(4):
            box(x,y-.02,.356+j*.053,.157,.032,.026,26)


def bench():
    for s in [-1,1]:
        box(s*.732,0,.445,.137,.77,.89,18)
    box(0,0,.943,1.869,.82,.106,21)
    board(-.212,-.092,.997,28)
    box(.596,.091,1.104,.337,.282,.216,24)
    for i in range(4):
        rod((.466+i*.079,.091,1.189),(.466+i*.079,.092,1.364+i%2*.064),.027,17,6)
    box(0,.371,.422,1.449,.064,.212,24)

def helmets():
    box(0,.232,.839,1.596,.098,1.678,18)
    for i in range(3):
        z=.149+i*.526
        box(0,0,z,1.617,.569,.073,21)
        for j in range(3):
            x=(j-1)*.51
            pot(x,0,z+.035,[(0,.19),(.118,.21),(.244,.138),(.274,.061)],24+(j+i)%5,9)
            box(x,-.168,z+.081,.277,.189,.033,17)
            for s in [-1,1]:
                box(x+s*.041,-.157,z+.196,.042,.061,.041,16)


def press():
    box(0,0,.339,1.242,.671,.678,17)
    for s in [-1,1]:
        box(s*.562,0,1.108,.081,.388,.886,19)
    box(0,0,1.519,1.299,.493,.132,28)
    for h in [.771,1.132]:
        box(0,0,h,.871,.414,.178,21)
    pot(0,0,1.212,[(0,.159),(.211,.166),(.248,.202)],18)
    box(0,0,.889,.764,.257,.05,26)
    for j in range(3):
        box(-.201+.164*j,-.345,.437,.102,.042,.12,24+j)


def wheels():
    box(0,0,.462,1.811,.812,.924,19)
    box(0,0,.959,1.886,.881,.084,18)
    for j in range(5):
        x=(j-2)*.334
        pot(x,0,.999,[(0,.033),(.521,.033)],21,6)
        for k in range(4):
            pot(x,0,1.003+k*.109,[(0,.118),(.098,.118)],24+j,8)
        rod((x,-.402,.581),(x,-.454,.581),.115,24+j,10)
        rod((x,-.451,.581),(x,-.471,.581),.052,17,8)


items={
    rack:("Deck tower","stacked boards",(1.172,1.728,.437),(-3.366,1.78,0,0)),
    helmets:("Helmet shelf","visor display",(1.593,1.653,.533),(0,1.78,0,0)),
    press:("Deck press","board former",(1.242,1.547,.645),(3.366,1.78,0,0)),
    bench:("Repair bench","truck tools",(1.841,1.071,.814),(-3.366,-1.78,0,0)),
    skates:("Roller skates","paired boots",None,(0,-1.78,0,0)),
    wheels:("Wheel counter","axle stacks",(1.829,1.253,.844),(3.366,-1.78,0,0)),
}
route=[(-4,0),(4,0)]
