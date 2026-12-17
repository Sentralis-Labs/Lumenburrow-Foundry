"""Bellheath. Wind-swept moorland."""
title="Bellheath   /   Peat and bloom"
from source.mesh import box,pot,rod,loft,palette
from math import pi,sin,cos
palette.extend("36262b 523834 72443b 967156 473e47 65606a 93868a 41523b 6d7c42 a2a251 974374 c15c85 ea99ab".split())
category="vegetation"
theme=["heath","rural"]


def heather():
    pot(0,0,0,[(0,.465),(.138,.371)],23,7)
    for i in range(8):
        a=i*pi/4
        x,y=.341*cos(a),.341*sin(a)
        h=.306+.101*(i%3)
        rod((x*.337,y*.337,.094),(x,y,h),.079,24)
        pot(x,y,h-.033,[(0,.091),(.085,.098),(.236,.029)],26+i%3,4)


def gorse():
    pot(0,0,0,[(0,.313),(.326,.498),(.539,.25)],23,7)
    for i in range(7):
        a=i*pi*2/7
        x,y=.353*cos(a),.353*sin(a)
        h=.274+.104*(i%3)
        pot(x,y,.174,[(0,.127),(h*.467,.186),(h,.024)],24+i%2,4)
        pot(x,y,h+.089,[(0,.087),(.082,.065)],15,4)


def tuft():
    pot(0,0,0,[(0,.314),(.084,.257)],17,6)
    for i in range(10):
        a=i*pi/5
        h=.356+.178*(i%4)
        p=(.221*cos(a)+h*.213,.221*sin(a),h)
        rod((0,0,.053),p,.034,24+i%2)
        pot(*p,[(0,.067),(.11,.049)],8,4)


def bank():
    for j in range(5):
        x=(j-2)*.446
        h=.61+.074*(j%3)
        y=.087*sin(j*2)
        box(x,y,h/2,.446,.797,h,17+j%2)
        box(x,y,h,.448,.814,.091,19)
        box(x,y,h+.082,.449,.864,.127,24)
        for s in [-1,1]:
            box(x+s*.113,y-.411,h-.13,.044,.036,.247,16)


def tor():
    for x,y,z,r,h in [(0,0,0,.958,.372),(-.152,0,.305,.683,.459),(.012,0,.697,.843,.274),(.111,.083,.939,.473,.244)]:
        pot(x,y,z,[(0,r*.853),(.227*h,r),(.823*h,r*.93),(h,r*.673)],20+int(10*z)%3,7)
    pot(-.583,-.224,.868,[(0,.154),(.112,.103)],25,6)


def peat():
    pot(0,0,0,[(0,.807),(.151,.722)],16,10)
    pot(0,0,.145,[(0,.694),(.023,.686)],11,10)
    for j in range(7):
        a=j*2*pi/7
        pot(.641*cos(a),.641*sin(a),.081,[(0,.256),(.152+.068*(j%2),.191)],23+j%3,6)
    for j in range(4):
        pot(.243*cos(j*2),.263*sin(j*2),.156,[(0,.089),(.034,.095)],24,5)


items={
    tor:("Granite tor","weathered rock",(1.321,.928,1.195),(-2.594,1.824,0,0)),
    bank:("Peat face","cut bank",(2.217,.776,.797),(.078,1.843,0,0)),
    peat:("Moor pool","wet hollow",None,(2.785,1.814,0,0)),
    heather:("Bell heather","pink spikes",None,(-2.562,-1.383,0,0)),
    gorse:("Gorse bush","yellow flowers",None,(0,-1.383,0,0)),
    tuft:("Cotton grass","windblown seed",None,(2.745,-1.383,0,0)),
}
route=[(-4,0),(4,0)]
