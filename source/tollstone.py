"""Tollstone. Crown paved trade route."""
title="Tollstone   /   Customs road"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("302438 553033 804238 a85538 c97d45 deac6c f6ce86 443c50 605568 847376 998381 b39f8e 23414e 2d666f 569687".split())
category="structure"
theme=["medieval","fantasy"]


def base(x,y,z,w,d,h):
    box(x,y,z+h/2,w,d,h,24)
    box(x,y,z+h-.04,w+.059,d+.059,.081,27)

def pave(ruts):
    box(0,0,.126,4,4,.252,23)
    for j in range(10):
        y=(j-4.5)*.4
        for i in range(9):
            x=(i-4)*.44
            h=.157-abs(i-4)*.013
            if ruts and 0<j<9 and abs(i-4)==2:
                if j==1:
                    box(x,0,.284,.438,3.2,.067,23)
                    for s in [-1,1]:
                        box(x+s*.187,0,.337,.064,3.2,.047,25)
                continue
            if ruts and 0<j<9 and i==4:
                box(x-.081,y,.317,.276,.4,.134,26)
                box(x+.137,y,.299,.156,.4,.099,24)
                continue
            c=24+(min(j,9-j)+i*7)%4
            box(x,y,.251+h*.5,.438,.4,h,c)
    for s in [-1,1]:box(1.986*s,0,.179,.028,4,.358,25)


def crown():
    pave(False)


def rut():
    pave(True)


def wall():
    for j in range(3):
        for k in range(5):
            box(0,(k-2)*.8,.133+j*.266,.434,.8,.266,24+(k+j)%3)
    box(0,0,.866,.536,4,.136,27)
    for y in [-1,1]:
        box(0,y,1.067,.438,.69,.266,24)
        box(0,y,1.237,.491,.74,.074,26)


def refuge():
    box(.628,0,.16,1.256,4,.32,24)
    for j in range(5):
        box(.628,(j-2)*.8,.346,1.256,.8,.052,25+j%2)
    for s in [-1,1]:
        box(.627,1.819*s,.791,1.252,.362,.842,24)
        box(.627,1.819*s,1.237,1.257,.362,.064,27)
    box(1.077,0,.792,.358,3.276,.844,25)
    box(1.077,0,1.248,.358,3.276,.076,27)
    for y in [-.817,.817]:
        box(.696,y,.516,.35,.251,.294,17)
    box(.697,0,.696,.429,2.264,.066,19)


def gate():
    for x in [-2.433,2.433]:
        base(x,0,0,.791,1.106,.537)
        for j in range(7):box(x,0,.742+.407*j,.684,.923,.407,24+j%3)
        base(x,0,3.39,.771,1.022,.197)
        box(x,-.483,2.316,.396,.046,1.061,29)
        box(x,-.512,2.414,.244,.032,.339,21)
    for j in range(13):
        a=pi*j/13
        loft([[(r*cos(t),y,3.566+1.035*r*sin(t)) for r,t in [(2.116,a),(2.116,a+pi/13),(2.756,a+pi/13),(2.756,a)]]
              for y in [-.462,.462]],24+j%3)
    box(0,-.483,5.912,.499,.173,.949,28)
    rod((0,-.521,5.965),(0,-.63,5.965),.183,21,8)


def boundary():
    base(0,0,0,.716,.686,.291)
    loft([[(x*r,y*r,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for z,r in [(.274,.294),(1.61,.18),(1.924,.037)]],26)
    box(0,0,1.389,.457,.464,.121,28)
    for j in range(3):box(0,-.246,.74+.132*j,.244,.056,.064,18)


items={
    crown:("Crown paving","cambered road",(4,.408,4),[(0,y,0,0) for y in [-8,0,8]]),
    rut:("Wheel ruts","worn paving",(4,.408,4),[(0,y,0,0) for y in [-4,4]]),
    wall:("Capped parapet","stone guard",(.434,.934,4),[(x,y,0,0) for x,y in [(-2.218,-4),(-2.218,4),(2.218,4)]]),
    refuge:("Refuge bay","sheltered seat",None,(2,-4,0,0)),
    gate:("Customs arch","wedge stones",None,(0,0,0,0)),
    boundary:("Boundary stone","carved tally",(.539,1.671,.536),(2.471,-8,0,0)),
}
proxies={
    "gate":[proxy(x,1.83,0,.759,3.66,1.011) for x in [-2.433,2.433]]+[proxy(0,5.624,0,2.584,1.533,.863)]+[proxy(x,4.897,0,.759,1.781,.871) for x in [-1.679,1.679]],
    "refuge":[proxy(.628,.185,0,1.256,.37,4),proxy(1.077,.837,0,.358,.929,3.27),proxy(.686,.546,0,.393,.342,2.26)]+[proxy(.627,.825,y,1.252,.907,.362) for y in [-1.819,1.819]],
}
route=[(0,9.4),(0,-9.4)]
route_height=1.338
