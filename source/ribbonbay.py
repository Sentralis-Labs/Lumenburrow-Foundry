"""Ribbonbay. Reef life."""
title="Ribbonbay   /   Coral"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("242141 613560 a43e68 e4616f f99353 ffc980 fff4cc 176272 2fa49f 84d6b4 5848a0 9782e3".split())
category="structure"
theme=["fantasy","coastal"]


def foot(r):
    pot(0,0,0,[(0,r),(.147,r*.89),(.239,r*.554)],23,8)


def fan():
    foot(.388)
    for j in range(9):
        a=(j-4)*.297
        x,z=1.527*sin(a),1.551*cos(a)
        end=(x,.177*sin(j),.177+z)
        mid=(.622*x,.093*sin(j),.177+.652*z)
        rod((0,0,.138),mid,.069,18,6)
        rod(mid,end,.041,19,5)
        for t in [-1,1]:
            rod(mid,(x+.227*t,.19*sin(j),.36+z),.032,19)
            rod(end,(x+.106*t,.116*sin(j),.479+z),.027,20)
        if j:
            rod(last,mid,.038,19,5)
        last=mid


def arms():
    foot(.681)
    for j in range(7):
        a=j*2.399
        x,y=.973*cos(a),.973*sin(a)
        h=.913+.337*sin(j*1.78)
        rod((0,0,.166),(.57*x,.57*y,.618),.119,17,6)
        rod((.57*x,.57*y,.618),(x,y,h),.093,18,6)
        for t in [-1,1]:
            u,v=x-.214*t*y,y+.214*t*x
            rod((x,y,h),(u,v,h+.362),.076,19,6)
            pot(u,v,h+.319,[(0,.081),(.155,.057)],22,6)
        rod((.57*x,.57*y,.61),(.61*x,.61*y,h+.426),.067,19,6)


def table():
    foot(.732)
    for i,(x,y,h,r) in enumerate([(-.59,.126,.528,.721),(.59,-.381,.755,.661),(.079,.147,1.076,.78)]):
        rod((0,0,.211),(x,y,h),.149,23,7)
        pot(x,y,h-.099,[(0,.166),(.111,r),(.19,r*.991),(.23,.332)],24+i%2,12)
        for j in range(10):
            a=j*.628
            pot(x+.838*r*cos(a),y+.838*r*sin(a),h+.066,[(0,.043),(.094,.033)],25,6)


def brain():
    foot(.811)
    pot(0,0,.082,[(0,.681),(.294,.818),(.682,.639),(.855,.369),(.943,.155)],20,12)
    for i in range(6):
        a=i*pi/3
        for j in range(9):
            def point(t):
                b=a+.171*sin(2*t)
                v=.171*t
                return (.819*cos(v)*cos(b),.819*cos(v)*sin(b),.388+.661*sin(v))
            rod(point(j),point(j+1),.069,21,5)

def clam():
    foot(.541)
    for i in range(9):
        a=(i-4)*.287
        x,y=.964*sin(a),-.886*cos(a)
        rod((0,.219,.258),(x,y,.48),.154,27 if i%2 else 26,7)
        rod((0,.153,.283),(x,.339-.091*cos(a),.527+.821*cos(a)),.151,27 if i%2 else 26,7)
    pot(0,-.319,.423,[(0,.169),(.12,.252),(.311,.204),(.397,.086)],22,10)


def eel():
    foot(.823)
    for i in range(7):
        a=i*2*pi/7
        pot(.49*cos(a),.49*sin(a),.114,[(0,.271),(.309,.258),(.49+.121*cos(i),.103)],23+i%2,7)
    for j in range(12):
        def pt(i):
            return (.266*sin(i*.693),-.021*i,.195+.137*i)
        rod(pt(j),pt(j+1),.115,26,8)
        rod(tuple(k+d for k,d in zip(pt(j),(0,.088,.009))),tuple(k+d for k,d in zip(pt(j+1),(0,.088,.009))),.067,21,6)
    x,y,z=pt(12)
    rod((x,y,z),(x,y-.408,z+.115),.133,26,8)
    for s in [-1,1]:
        pot(x+.096*s,y-.284,z+.116,[(0,.046),(.053,.042)],22,6)
        rod((x+.079*s,y-.342,z+.173),(x+.093*s,y-.496,z+.247),.027,21,6)


items={
    fan:("Sunset fan","gorgonian coral",(2.778,1.266,.281),(-2.547,1.546,0,0)),
    arms:("Antler reef","staghorn coral",(1.491,1.293,1.556),(1.856,1.596,0,0)),
    table:("Plated coral","reef shelf",(1.821,.944,1.174),(-2.917,-.441,0,0)),
    brain:("Maze dome","brain coral",(1.397,.873,1.312),(3.757,-.502,0,0)),
    clam:("Pearl throat","giant clam",(.994,.768,.912),(1.544,-.811,0,0)),
    eel:("Ribbon eel","reef den",(1.319,.584,1.351),(-1.113,-1.472,0,0)),
}
route=[(0,2.869),(0,-2.511)]
