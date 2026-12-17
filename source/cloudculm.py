"""Cloudculm. Bamboo valley."""
title="Cloudculm   /   Bamboo grove"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
theme=["fantasy","forest"]
category="structure"
palette.extend("37313a 564036 835839 a57845 c59551 f1ce79 374328 596436 84913e bdbe58 69736b aaa887".split())


categories={"grove":"vegetation","stump":"vegetation","shoot":"vegetation","palm":"vegetation"}


def grove():
    for i in range(3):
        x,y=.291*cos(i*2.094),.291*sin(i*2.094)
        h=3.749+.532*i
        pot(x,y,0,[(0,.124),(h,.074)],22+i,5)
        for j in range(2):
            z=h*(.256+.388*j)
            pot(x,y,z,[(0,.134-j*.009),(.058,.131-j*.009)],25,4)
        for s in [-1,1]:
            for j in range(2):
                def leaf(t,w,z):
                    a=x+t*s
                    b=y-t*(.41-j)
                    return [(a,b-w,z-.28*w),(a,b+w,z-.28*w),(a,b,z+.42*w)][::s]
                loft([leaf(0,.023,h*.813),leaf(.338,.133,h*.862),leaf(.617,.012,h*.854-.183*j)],24+j)


def stump():
    pot(0,0,0,[(0,.423),(.083,.417),(.559,.366)],23,8)
    pot(0,0,.527,[(0,.38),(.046,.389)],25,8)
    pot(0,0,.573,[(0,.323),(.011,.32)],16,8)
    for i in range(7):
        a=i*pi/4
        rod((.352*cos(a),.352*sin(a),.441),(.379*cos(a),.379*sin(a),.647+.224*(i%3)),.077,24,4)


def shoot():
    pot(0,0,0,[(0,.347),(.532,.299),(1.449,.034)],23,7)
    for i in range(4):
        for s in [-1,1]:
            z=.041+.237*i
            x=(.291-.052*i)*s
            rod((.527*x,0,z+.113),(1.473*x,.041,z+.45),.144-.018*i,19+i%2,5)
    pot(0,0,1.14,[(0,.11),(.402,.025)],25,6)


def palm():
    pot(0,0,0,[(0,.177),(1.366,.104)],18,6)
    for i in range(3):
        t=2.094*i
        u,v=cos(t),sin(t)
        rod((0,0,1.091),(.61*u,.61*v,1.416),.048,22)
        for j in range(5):
            a=(j-2)*.31
            rod((.597*u,.597*v,1.401),((.61+.526*cos(a))*u-.698*sin(a)*v,(.61+.526*cos(a))*v+.698*sin(a)*u,1.414+.698*cos(a)),.141,23+j%2)


def lantern():
    pot(0,0,0,[(0,.451),(.127,.417),(.221,.239),(.39,.147),(.889,.183),(1.001,.439),(1.094,.437)],26,8)
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*.214,t*.214,1.311,.088,.088,.561,26)
    pot(0,0,1.073,[(0,.193),(.475,.194)],21,8)
    pot(0,0,1.518,[(0,.36),(.129,.627),(.184,.609),(.427,.107)],26,8)
    pot(0,0,1.929,[(0,.119),(.121,.169),(.279,.054)],27,8)
    for j in range(7):
        pot(.435*cos(2.399*j),.435*sin(2.399*j),1.708,[(0,.079),(.081,.084),(.112,.041)],23+j%2,5)


def vine():
    for s in [-1,1]:
        for t in [-1,1]:
            x=1.264*s
            y=.116*t
            pot(x,y,0,[(0,.117),(3.163,.096)],23,7)
            for j in range(6):
                pot(x,y,.168+.51*j,[(0,.126),(.046,.126)],25,6)
        rod((-1.763,.14*s,2.837),(1.763,.14*s,2.837),.128,23,8)
        rod((s*1.226,0,1.907),(s*.694,0,2.814),.115,18,6)
        for j in range(4):
            z=2.534+j*.093
            box(1.264*s,0,z,.271,.534,.042,17)
        for j in range(6):
            a=pi*j/6
            rod((s*(.31+.857*cos(a)),-.314,2.828-.34*sin(a)),(s*(.31+.857*cos(a+pi/6)),-.314,2.828-.34*sin(a+pi/6)),.047,22)
            rod((s*(.31+.857*cos(a)),-.314,2.828-.34*sin(a)),(s*(.141+.857*cos(a)),-.35,2.632-.34*sin(a)),.074,24,5)


items={
    grove:("Culm stand","bamboo clump",(.618,3.767,.577),[(-2.974,y,0,0) for y in [1.514,-.308]]),
    stump:("Split culm","bamboo stump",(.642,.538,.659),(-1.427,-1.57,0,0)),
    shoot:("Bamboo spear","giant shoot",(.577,1.124,.517),(-2.72,-2.019,0,0)),
    palm:("Fan palm","palmetto",(.286,1.35,.297),(2.972,.565,0,0)),
    lantern:("Moss lantern","limestone garden",(.487,1.778,.511),(1.865,-1.639,0,0)),
    vine:("Vine gateway","bamboo lintel",None,(0,1.536,0,0)),
}
proxies={"vine":[proxy(s*1.264,1.582,0,.261,3.164,.468) for s in [-1,1]]+[proxy(0,2.733,0,2.276,.444,.559)]}
route=[(0,2.839),(0,-2.946)]
