"""Nectarglen. Nectar beds for the moon garden."""
title="Nectarglen   /   Nectar beds"
from source.mesh import box,rod,pot,loft,palette
from math import sin,cos,pi
theme=["woodland","fantasy"]
palette.extend("1e2037 49314a 6e4359 9a4854 db5938 f59536 f8c854 f5e8a3 255253 378879 89ba63 d4e986 49448a 7c74cd beafef".split())

category="vegetation"


def stalk(h):
    pot(0,0,0,[(0,.036),(h,.021)],24,5)
    for s in [-1,1]:
        z=h*(.33+s*.1)
        rod((0,0,z),(s*.274,.093,z+.182),.081,26 if s==1 else 25)


def cone():
    stalk(.814)
    pot(0,0,.765,[(0,.116),(.084,.147),(.217,.064)],21,8)
    for j in range(11):
        a=j*2*pi/11
        rod((.078*cos(a),.078*sin(a),.821),(.336*cos(a),.336*sin(a),.708),.078,19+j%2)


def cluster(x,y,z,c,r):
    for j in range(5):
        a=j*2*pi/5
        pot(x+r*cos(a),y+r*sin(a),z,[(0,r*.401),(.9*r,.769*r)],c,4)


def lantana():
    stalk(.52)
    pot(0,0,.495,[(0,.037),(.043,.111),(.101,.068)],24,5)
    cluster(0,0,.479,20,.137)
    cluster(0,0,.561,21,.089)
    pot(0,0,.581,[(0,.053),(.112,.084)],22,6)
    rod((0,0,.214),(-.283,-.045,.374),.029,24)
    cluster(-.283,-.045,.363,22,.081)
    pot(-.283,-.045,.374,[(0,.045),(.074,.044)],20,4)


def verbena():
    pot(0,0,0,[(0,.047),(.644,.022)],25,5)
    for i in range(3):
        a=i*2*pi/3
        x,y,z=.21*cos(a),.21*sin(a),.793+.12*i
        rod((0,0,.587),(x,y,z),.027,24)
        cluster(x,y,z-.012,28+i,.076)
        pot(x,y,z,[(0,.046),(.097,.043)],30,4)


def milkweed():
    pot(0,0,0,[(0,.041),(.743,.029)],25,5)
    for i in range(7):
        a=i*2.4
        z=.094+i*.078
        rod((0,0,z),(.312*cos(a),.312*sin(a),z+.096),.099,25+i%2)
    for a in [-.4,.4]:
        rod((0,0,.391),(a*.443,0,.763),.089,26)
    cluster(0,0,.705,19,.133)
    cluster(0,0,.776,30,.093)
    pot(0,0,.791,[(0,.069),(.127,.074)],23,4)

def pool():
    pot(0,0,0,[(0,.493),(.059,.564),(.094,.512)],18,12)
    pot(0,0,.093,[(0,.43),(.011,.407)],25,10)
    for i in range(8):
        a=i*pi/4
        pot(.447*cos(a),.447*sin(a),.068,[(0,.118),(.056,.133),(.087+i%3*.029,.071)],17+i%3,4)
    for x in [-.201,.129]:
        pot(x,.065,.094,[(0,.095),(.061,.068)],23,5)


def chrysalis():
    pot(0,0,0,[(0,.132),(.086,.093),(.837,.037)],18,6)
    rod((0,0,.637),(.419,0,.866),.052,18,5)
    rod((0,0,.47),(-.26,0,.617),.085,26)
    rod((.19,0,.743),(.304,.147,.922),.084,25)
    for x,z in [(.138,.716),(.363,.833)]:
        pot(x,0,z-.273,[(0,.019),(.067,.05),(.211,.079),(.264,.033)],26,7)
        pot(x,0,z-.096,[(0,.078),(.032,.081)],22,7)
        rod((x,0,z-.036),(x,0,z+.021),.017,24)


items={
    cone:("Sun cone","drooping rays",None,(-1.789,.973,0,0)),
    verbena:("Verbena","violet sprays",None,(0,.973,0,0)),
    milkweed:("Milkweed","paired pods",None,(1.789,.973,0,0)),
    lantana:("Lantana","flame clusters",None,(-1.789,-.961,0,0)),
    pool:("Mineral puddle","salt stones",None,(0,-.961,0,0)),
    chrysalis:("Cocoon twig","gold bands",None,(1.789,-.961,0,0)),
}
route=[(-2.256,0),(2.256,0)]
