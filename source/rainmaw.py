"""Rainmaw. Roof channels and stone water mouths."""
title="Rainmaw   /   Cathedral roof"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("372830 703c34 ba603c dd9454 ffd497 374351 5c7184 a6becc d7eaf0 fffaff 388980 86d6bf".split())
category="structure"


def parapet():
    box(0,0,.33,3,.571,.66,21)
    for s in [-1,1]:
        box(s*.906,0,.924,1.188,.571,.528,22)
        box(s*.921,0,1.223,1.158,.724,.125,23)
        for j in range(3):
            x=s*(.514+j*.371)
            box(x,-.292,.478,.292,.096,.936,22)
            rod((x,-.346,.719),(x,-.397,.719),.126,24)
    box(0,0,.103,3,.695,.206,22)


def trough():
    box(0,-.469,.055,.554,1.683,.11,21)
    for s in [-1,1]:
        box(s*.241,-.469,.146,.072,1.678,.234,23)


def bat():
    trough()
    for s in [-1,1]:
        rod((.166*s,-.533,.216),(.883*s,-.828,.746),.094,21,6)
        for j in range(4):
            x=.339+j*.161
            rod((x*s,-.601-j*.068,.312+j*.121),((x+.123)*s,-1.129,.149+j*.091),.132,22,5)
        rod((.212*s,-.918,.268),(.271*s,-.896,.674),.123,22,5)
        rod((.171*s,-1.331,.378),(.171*s,-1.412,.378),.094,20,8)
        rod((.171*s,-1.401,.378),(.171*s,-1.446,.378),.052,16,7)
        rod((.061*s,-1.338,.334),(.068*s,-1.338,.194),.043,24,5)
    box(0,-1.207,.367,.603,.345,.139,22)
    box(0,-1.238,.052,.592,.294,.103,23)


def carp():
    trough()
    for s in [-1,1]:
        for j in range(5):
            y=-.479-j*.173
            rod((.241*s,y,.169),(.343*s,y,.169),.157,26 if j%2 else 22,8)
        rod((.268*s,-.928,.127),(.719*s,-.461,.409),.119,23,5)
        rod((.31*s,-1.13,.24),(.391*s,-1.13,.24),.114,24,9)
        rod((.38*s,-1.13,.24),(.406*s,-1.13,.24),.057,21,7)
    box(0,-1.02,.338,.564,.547,.162,26)
    for i in range(10):
        def lip(j):
            return (.31*cos(j*pi/5),-1.336,.236+.167*sin(j*pi/5))
        rod(lip(i),lip(i+1),.046,23,6)

def pipe():
    pot(0,0,0,[(0,.203),(.162,.213),(.261,.137),(2.43,.137),(2.5,.204)],21,10)
    for i in range(10):
        a=i*pi/5
        rod((.132*cos(a),.132*sin(a),.21),(.132*cos(a),.132*sin(a),2.454),.022,22,5)
    for z in [.318,1.226,2.32]:
        pot(0,0,z,[(0,.185),(.081,.185)],23,10)
        box(0,.191,z+.031,.243,.251,.074,21)


def collector():
    pot(0,0,0,[(0,.16),(.146,.184),(.439,.513),(.563,.529),(.561,.458),(.412,.413),(.142,.106)],21,10)
    for j in range(10):
        a=j*pi/5
        rod((.167*cos(a),.167*sin(a),.139),(.511*cos(a),.511*sin(a),.469),.042,23,6)
    for j in range(10):
        def rim(i):
            return (.516*cos(i*pi/5),.516*sin(i*pi/5),.501)
        rod(rim(j),rim(j+1),.041,26,6)


def valley():
    box(0,0,.043,.382,2.561,.086,21)
    for s in [-1,1]:
        rod((s*.171,-1.28,.112),(s*.171,1.28,.112),.054,23,8)
        for i in range(6):
            y=(i-2.5)*.421
            rod((s*.172,y,.192),(s*.699,y,.562),.284,22 if i%2 else 21)


items={
    parapet:("Pierced coping","scupper stone",(3,1.25,.577),[(-1.5,1.482,2.583,0),(1.5,1.482,2.583,0)]),
    bat:("Winged gargoyle","bat spout",None,(-1.5,1.482,3.243,0)),
    carp:("Carved carp","fish spout",None,(1.5,1.482,3.243,0)),
    pipe:("Fluted leader","downpipe",(.328,2.5,.328),[(-1.5,.133,0,0),(1.5,.133,0,0)]),
    collector:("Lead hopper","rain receiver",None,[(-1.5,.133,2.5,0),(1.5,.133,2.5,0)]),
    valley:("Open channel","roof valley",None,(0,-.748,0,0)),
}
route=[(-2.814,2.58),(2.814,2.58)]
