"""Bromelvale. Rainforest understory under a buttressed canopy."""
from source.mesh import box,rod,pot,loft,palette
from math import sin,cos,pi
category="vegetation"
theme=["nature","tropical"]
title="Bromelvale   /   Forest floor"
palette.extend("2a2839 4b373e 775040 a07245 133d41 1e5f50 278258 58a84b a4c54b f1bd52 d8433d f47946 ffd495".split())


def frond(x,y,z,a,r,h,w,c):
    u,v=cos(a),sin(a)
    loft([[(x+u*r*d-v*b,y+v*r*d+u*b,z+H+t) for d,b,H in [
        (0,0,0),(.48,-w,.58*h),(1,0,h),(.48,w,.58*h)]]
        for t in [0,.019]],c)


def tree():
    pot(0,0,0,[(0,.579),(1.773,.329),(4.715,.236)],17,6)
    for i in range(6):
        a=pi*i/3
        u,v=cos(a),sin(a)
        loft([[(u*r-v*b,v*r+u*b,h) for r,b in [(.24,-w),(R,-w*.3),(R,w*.3),(.24,w)]]
              for R,w,h in [(1.451,.233,0),(.479,.099,1.683)]],18+i%2)
    for i in range(4):
        a=i*2.399
        x,y=1.011*cos(a),1.104*sin(a)
        h=4.286+i*.317
        rod((0,0,h-.973),(x,y,h),.157,18)
        pot(x,y,h-.144,[(0,.432),(.487,1.584),(1.273,.729)],20+i,5)
    pot(0,0,5.375,[(0,.819),(.695,1.645),(1.118,.644)],22,5)


def nest():
    pot(0,0,0,[(0,.227),(.219,.141)],17,7)
    for j in range(10):
        a=j*2.399
        r=.614+.153*sin(j*4)
        h=.421+.136*sin(j*7)
        p=(r*cos(a),r*sin(a),h)
        frond(0,0,.102,a,r,h-.102,.14,21+j%3)
        frond(*p,a,.163,-.241,.082,23+j%2)


def ginger():
    pot(0,0,0,[(0,.096),(1.136,.029)],21,6)
    for i in range(8):
        frond(0,0,.133+i*.102,i*2.61,.572-.037*i,.18,.116,22+i%2)
    for i in range(7):
        a=i*2.4
        r=.138-.009*i
        pot(.053*cos(a),.053*sin(a),.927+i*.082,[(0,r),(.157,.033)],26+i%2,5)


def bromeliad():
    pot(0,0,0,[(0,.125),(.112,.095)],21,5)
    for i in range(16):
        frond(0,0,.068,i*2.4,.464-.024*i,.074+.026*i,.11-.003*i,21+i%3 if i<10 else 26+i%2)
    pot(0,0,.083,[(0,.042),(.337,.037),(.44,.016)],25,6)


def cups():
    rod((-.631,0,.157),(.664,0,.157),.164,17,8)
    pot(0,0,0,[(0,.168),(.124,.167)],16,6)
    for i in range(5):
        x=(i-2)*.233
        y=.117*sin(3.8*i)
        pot(x,y,.214,[(0,.046),(.126,.062),(.195,.139)],27,5)
        pot(x,y,.409,[(0,.114),(.008,.119)],26,5)


def vines():
    pot(0,0,0,[(0,.153),(.207,.102)],20,6)
    for i in range(14):
        def knot(j):
            return (.196*sin(j*.85),.184*cos(j*.85),.083+j*.156)
        rod(knot(i),knot(i+1),.039,21)
        if i%2==0:
            frond(*knot(i),i*.85,.245,-.066,.108,23)
    rod((0,0,.097),(0,0,2.347),.092,18,5)
    rod((0,0,.159),knot(0),.052,18)


items={
    tree:("Buttress giant","canopy roots",(.891,4.296,.897),(-2.344,1.048,0,0)),
    nest:("Nest fern","arching fronds",None,(-1.763,-1.153,0,0)),
    ginger:("Wild ginger","scarlet spike",None,(1.189,-1.277,0,0)),
    bromeliad:("Rain bromeliad","cup bloom",None,(2.191,-.233,0,0)),
    cups:("Cup colony","fungi log",None,(1.475,1.693,0,0)),
    vines:("Liana column","spiral vine",(.212,2.263,.229),(1.244,.42,0,0)),
}
route=[(0,2.197),(0,-2.367)]
