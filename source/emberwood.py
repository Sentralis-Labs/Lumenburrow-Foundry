"""Emberwood. Giants in a coastal redwood forest."""
title="Emberwood   /   Coast range"
from source.mesh import box,rod,pot,loft,palette
from math import sin,cos,pi
palette.extend("39212a 5e302e 8e4132 b85e3b e69b5e f3c379 143536 215144 316847 579045 96bd53".split())
category="structure"
theme=["forest","nature"]


def giant():
    pot(0,0,0,[(0,1.83),(.731,1.55),(1.911,1.22),(3,1.2),(10,1.2),(16,.823),(24,.241),(26,.12)],18,16)
    for i in range(12):
        a=i*pi/6
        x,y=cos(a),sin(a)
        rod((1.46*x,1.46*y,.314),(1.107*x,1.107*y,2.816),.222,17+i%3)
    for j in range(15):
        a=2.4*j
        r=3.847-.134*j
        x,y=r*cos(a),r*sin(a)
        z=11+j*.91
        rod((0,0,z),(x,y,z+.67),.136,17,5)
        pot(x*.784,y*.784,z+.391,[(0,r*.419),(.521,r*.642),(1.573,r*.277),(2.457,.113)],22+j%4,7)
    pot(0,0,21,[(0,1.732),(1.172,2.341),(6.273,.122)],24,9)


def hollow():
    for i in range(13):
        a=(i-2)*pi/8
        x,y=cos(a),sin(a)
        h=5.337+.738*cos(3*a)+.326*sin(7*a)
        pot(x*1.731,y*1.731,0,[(0,.536),(1.2,.436),(h-.451,.367),(h,.135)],17+i%3,6)
    for j in range(4):
        box(0,-1.405,2.764+j*.54,2.435-j*.083,.452,.54,18-j%2)


def scar():
    pot(0,0,0,[(0,1.249),(.294,1.108),(1.144,.879)],17,11)
    for j in range(4):
        pot(0,0,1.142+j*.008,[(0,.843-j*.205),(.011,.831-j*.205)],21-j%2,11)
    for i in range(6):
        a=i*.511
        pot(.817*cos(a),.817*sin(a),.857,[(0,.277),(.432,.242),(1.727-.19*i,.082)],16,6)


def roots():
    pot(0,0,0,[(0,.828),(.441,.791),(1.497,.46)],18,7)
    for j in range(7):
        a=(j-3)*.474
        x,y=sin(a),-cos(a)
        l=2+.462*cos(j*3)
        rod((x*.237,y*.237,1.187),(x*l,y*l,.235),.277,17+j%3)
        pot(x*l,y*l,0,[(0,.315),(.233,.284)],17,6)


def fallen():
    r=.864/cos(pi/12)
    rod((-4.217,0,.864),(4.217,0,.864),r,18,12)
    for i in range(5):
        rod((4.216+i*.012,0,.864),(4.231+i*.012,0,.864),.813-i*.153,20+i%2,12)
        pot(i*1.114-2,.024,1.494,[(0,.441),(.224,.592),(.452,.341)],23+i%3,7)
    for x in [-3.24,1.86]:
        rod((x,0,1.184),(x+.414,-1.047,1.827),.194,17,6)


def fern():
    pot(0,0,0,[(0,.139),(.156,.114)],23,6)
    for i in range(8):
        a=i*pi/4
        x,y=cos(a),sin(a)
        h=.675+.164*sin(4*i)
        rod((0,0,.073),(.724*x,.724*y,h),.037,24)
        for k in range(3):
            r=.211+k*.167
            z=.073+r/.724*(h-.073)
            for s in [-1,1]:
                w=s*(.168-.036*k)
                rod((x*r,y*r,z),(x*(r+.231)-w*y,y*(r+.231)+w*x,z+.111),.061,24+(k+i)%3)


items={
    giant:("Coast redwood","canopy tree",(2.4,15,2.4),(-4,4,0,0)),
    hollow:("Shelter snag","hollow trunk",None,(3,3,0,0)),
    scar:("Burnt stump","char growth",(1.86,1.134,1.84),(-4,-2,0,0)),
    roots:("Buttress roots","forest bank",None,(-6,2,0,17)),
    fallen:("Nurse log","fallen tree",(8.43,1.727,1.685),(2,-2,0,0)),
    fern:("Sword fern","serrated fronds",None,[(-2,1,0,0),(-3,-.42,0,43),(5,1,0,14)]),
}
route=[(3,0),(3,-3)]
