"""Scoriawake. Botanical props for a volcanic ridge."""
from source.mesh import pot,loft,rod,palette
from math import sin,cos,tau
category="vegetation"
theme=["volcanic","fantasy"]
title="Scoriawake   /   Caldera flora"
palette.extend("251f37 403149 684259 9b4242 d24131 fa6d32 ffa835 ffdf76 2b4149 496166 779176 aebf79".split())
sides=(-1,1)


def bud(x,y,z,r,h,c):
    pot(x,y,z,[(0,r*.49),(.48*h,r),(h,r*.18)],c,5)


def fern():
    pot(0,0,0,[(0,.189),(.143,.123)],17,6)
    for k in range(3):
        a=tau*k/3
        def q(r,t,z):
            return (r*cos(a)-t*sin(a),r*sin(a)+t*cos(a),z)
        rod(q(0,0,.07),q(.691,0,.556),.031,24)
        for j in range(3):
            r=.169+j*.176
            z=.07+r*.702
            for s in sides:
                rod(q(r,0,z),q(r+.154,s*(.242-.045*j),z+.091),.057,25+j,3)


def tree():
    loft([[(x+r*cos(i*tau/6),r*sin(i*tau/6),z) for i in range(6)]
          for x,z,r in [(0,0,.468),(-.23,.66,.179),(.113,1.813,.165),(-.171,2.417,.084)]],17)
    for j in range(4):
        a=j*tau/4+.34
        h=1.923+.127*j
        x,y=.934*cos(a),.934*sin(a)
        rod((.058,0,1.338+j*.168),(x,y,h),.122,16,5)
        bud(x,y,h-.094,.539,.861,19+j%3)
    bud(-.173,0,2.281,.827,1.246,21)
    bud(-.14,-.31,2.721,.413,.977,22)


def petals():
    pot(0,0,0,[(0,.212),(.143,.139)],16,5)
    for j in range(3):
        a=tau*j/3
        x,y=.246*cos(a),.246*sin(a)
        h=.342+.127*j
        rod((0,0,.06),(x,y,h),.044,17)
        for k in range(4):
            b=tau*k/4
            rod((x,y,h),(x+.174*cos(b),y+.174*sin(b),h+.106),.095,20+j,3)
        bud(x,y,h,.09,.173,23)


def spears():
    pot(0,0,0,[(0,.294),(.158,.215)],24,6)
    for j in range(7):
        a=j*tau/7
        r=.413+.094*(j%2)
        h=.672+.196*(j%3)
        loft([[(x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),z) for x,y in
               [(d-w,0),(d,-w),(d+w,0),(d,w)]] for d,z,w in
               [(.086,.106,.063),(.41*r,h*.66,.172),(r,h,.016)]],24+j%4)
    bud(0,0,.098,.151,1.217,22)


def shelf():
    pot(0,0,0,[(0,.431),(.277,.36),(.876,.192)],16,6)
    for j in range(5):
        a=2.4*j
        x,y=.282*cos(a),.282*sin(a)
        z=.177+.142*j
        pot(x,y,z,[(0,.104),(.073,.303),(.118,.276)],18,6)
        pot(x,y,z+.062,[(0,.309),(.035,.308)],21+j%3,6)


def lantern():
    pot(0,0,0,[(0,.22),(.185,.117),(.981,.061)],24,6)
    for s in sides:
        rod((0,0,.683),(s*.443,0,1.173),.059,25)
        rod((s*.443,0,1.173),(s*.697,0,1.091),.051,25)
        bud(s*.688,0,.521,.231,.584,20)
        bud(s*.688,0,.481,.147,.226,23)
    bud(0,0,.873,.144,.539,26)


items={
    fern:("Ash fern","silver fronds",None,(-1.264,-1.523,0,14)),
    tree:("Ember tree","burning crown",(.537,2.174,.529),(-1.691,1.174,0,0)),
    petals:("Basalt bloom","cluster flowers",None,(-2.617,-1.064,0,0)),
    spears:("Sulfur spears","spiny rosette",None,(2.393,-1.169,0,0)),
    shelf:("Lava bracket","shelf fungus",(.571,.785,.554),(1.179,-.829,0,0)),
    lantern:("Coal lantern","hanging fruit",None,(1.741,1.186,0,0)),
}
route=[(0,2.637),(0,-2.547)]
