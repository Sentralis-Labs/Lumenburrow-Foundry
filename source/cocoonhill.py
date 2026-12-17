"""Cocoonhill. Silkworm feeding and reeling."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Cocoonhill   /   Silk farm"
palette.extend("47303b 724337 996443 c28346 e8bb54 fce68a 48583e 708539 a1b94f bfd266 44878b 84cbbb".split())


categories={"mulberry":"vegetation"}


def mulberry():
    pot(0,0,0,[(0,.364),(.331,.199)],17,7)
    for j in range(4):
        a=j*pi/2
        x,y=.683*cos(a),.683*sin(a)
        z=1.227+.414*(j%2)
        rod((0,0,.127),(x,y,z),.099,17,4)
        pot(x,y,z-.21,[(0,.244),(.331,.591),(.806,.23)],22+j%3,6)
        pot(x*1.442,y*1.442,z-.171,[(0,.051),(.099,.083),(.193,.053)],16,4)


def tower():
    for s in [-1,1]:
        for t in [-1,1]:
            box(.514*s,.337*t,.906,.076,.072,1.812,17)
    for j in range(5):
        h=.164+j*.371
        box(0,0,h,1.09,.871,.084,18)
        for s in [-1,1]:
            box(0,.407*s,h+.073,.977,.06,.083,19)
        for i in range(7):
            x=(i-3)*.128
            y=.182*(-1)**i
            pot(x,y,h+.036,[(0,.046),(.082,.074),(.19,.042)],21,5)


def wheel():
    for s in [-1,1]:
        box(.326*s,0,.093,.173,1.369,.186,17)
        rod((.326*s,-.556,.147),(.326*s,0,1.052),.067,18)
        rod((.326*s,.556,.147),(.326*s,0,1.052),.067,18)
        for j in range(6):
            y,z=.558*cos(j*pi/3),.558*sin(j*pi/3)
            rod((.237*s,0,.926),(.237*s,y,.926+z),.031,19,6)
            if s<0:
                rod((-.281,y,.926+z),(.281,y,.926+z),.047,18,6)
                for x in [-.129,.071,.147]:
                    rod((x,y,.926+z),(x,.558*cos((j+1)*pi/3),.926+.558*sin((j+1)*pi/3)),.026,21,6)
    rod((-.41,0,.926),(.54,0,.926),.063,16,8)
    rod((.517,0,.928),(.517,.274,.931),.041,17,6)
    rod((.517,.274,.931),(.761,.274,.931),.043,20,6)


def skein():
    for s in [-1,1]:
        box(.71*s,0,.076,.156,.726,.152,17)
        box(.71*s,0,.834,.094,.108,1.668,18)
    rod((-.824,0,1.537),(.824,0,1.537),.071,17,8)
    for j in range(6):
        x=(j-2.5)*.217
        for s in [-1,1]:
            rod((x,0,1.621),(x,s*.089,1.434),.051,21,5)
            rod((x,s*.089,1.434),(x,s*.033,.551+.062*(j%2)),.062,21,5)
        pot(x,0,.607+.065*(j%2),[(0,.11),(.085,.109)],26,7)


def leaves():
    pot(0,0,0,[(0,.34),(.42,.496),(.519,.52),(.538,.454),(.397,.372)],19,10)
    for i in range(11):
        a=i*2*pi/11
        x,y=cos(a),sin(a)
        rod((.309*x,.309*y,.397),(.523*x,.523*y,.633+.202*(i%3)),.112,22+i%3,5)
    for i in range(12):
        a,b=i*pi/12,(i+1)*pi/12
        rod((.502*cos(a),0,.476+.796*sin(a)),(.502*cos(b),0,.476+.796*sin(b)),.039,17,5)
    pot(0,0,.377,[(0,.288),(.373,.187)],23,8)


def mat():
    for j in range(12):
        box(0,(j-5.5)*.089,.047,1.562,.086,.094,18+j%2)
    for i in range(5):
        x=(i-2)*.277
        for j in [-1,1]:
            y=.253*j
            pot(x,y,.092,[(0,.11),(.068,.13)],22+i%3,5)
            for k in range(4):
                pot(x+.047*(k-1.5),y+.031*sin(k+i),.156,[(0,.029),(.051,.039)],21,5)


items={
    mulberry:("Mulberry coppice","feed leaves",(.441,.814,.439),(-1.881,1.491,0,0)),
    tower:("Cocoon trays","sorting tower",(1.061,1.786,.842),(1.523,1.308,0,0)),
    wheel:("Silk reel","thread spooling",(.834,1.329,1.231),(1.451,-.348,0,0)),
    skein:("Skein frame","hanging strands",(1.502,1.542,.373),(-1.737,-.336,0,0)),
    leaves:("Mulberry basket","leaf carrier",(.862,.824,.855),(-1.491,-1.687,0,0)),
    mat:("Silkworm mat","feeding tray",None,(1.58,-1.927,0,0)),
}
route=[(0,2.259),(0,-2.751)]
