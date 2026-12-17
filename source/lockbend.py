"""Lockbend. Curved cobble markings show the bank turning east."""
from math import sin,cos,tau
from source.mesh import box,pot,rod,palette

category="structure"
title="Lockbend   /   Canal towpath"
palette.extend("363847 53545b 736962 948671 ad9e87 706048 774633 503334 338285 cf9140".split())


def turn():
    box(0,0,.156,2.4,2.4,.312,17)
    for i in range(6):
        for j in range(6):
            box(.4*i-1,.4*j-1,.331,.395,.395,.058,18+(i+j*j)%3)
    for j in range(10):
        a=j*tau/40
        b=(j+1)*tau/40
        rod((1.2-1.17*cos(a),-1.2+1.17*sin(a),.358),
            (1.2-1.17*cos(b),-1.2+1.17*sin(b),.358),.035,25,6)
    for i in range(6):
        box(-1.12,.4*i-1,.404,.157,.394,.102,17+i%2)
        if i:
            box(.4*i-1,1.12,.404,.392,.157,.102,17+i%2)


def bay():
    box(0,0,.15,3.6,3.2,.30,17)
    for j in range(8):
        for i in range(6):
            box(.6*i-1.5,.4*j-1.4,.328,.592,.394,.064,18+(j+2*i)%3)
    for i in range(8):
        box(-1.71,.4*i-1.4,.397,.16,.394,.11,18)
    for i in range(4):
        x=1.485
        box(x,.8*i-1.2,.367,.466,.669,.059,16)
        for k in range(6):
            box(x,.8*i-1.47+.108*k,.401,.446,.055,.034,24)


def timber():
    pot(0,0,0,[(0,.167),(.842,.138),(.88,.12)],22,9)
    pot(0,0,.876,[(0,.119),(.011,.112)],19,9)
    for z in (.077,.657):
        pot(0,0,z,[(0,.177-z*.025),(.074,.177-z*.025)],16,9)
    for i in range(4):
        pot(0,0,.42+i*.052,[(0,.167),(.023,.181),(.051,.168)],25,9)


def roller():
    box(0,0,.078,.54,.512,.156,18)
    pot(0,0,.15,[(0,.218),(.095,.158),(.739,.104)],16,8)
    pot(0,0,.268,[(0,.237),(.085,.236),(.13,.158),(.406,.158),(.461,.231),(.517,.231)],24)
    pot(0,0,.87,[(0,.147),(.064,.115)],25,8)


def ring():
    box(0,0,.058,.53,.326,.116,17)
    for s in (-1,1):
        pot(.194*s,0,.115,[(0,.037),(.035,.036)],25,6)
    box(0,0,.16,.123,.16,.154,16)
    def point(i):
        return (.153*cos(i*tau/12),0,.348+.153*sin(i*tau/12))
    for i in range(12):
        rod(point(i),point(i+1),.029,24,7)


def footing():
    for j in range(5):
        w=1.39-.112*j
        for i in (-1,1):
            box(w*i*.25,0,.177+.354*j,w*.5-.006,1.208-j*.087,.354,17+(j+(i>0))%3)
    box(0,0,1.876,1.166,.972,.212,20)
    for s in (-1,1):
        box(.349*s,0,2.101,.222,.82,.238,23)
        box(.349*s,-.411,2.101,.128,.013,.123,22)


items={
    turn:("Bank elbow","cobbles stripe",(2.4,.36,2.4),(0,0,0,0)),
    bay:("Passing bay","grates walkway",(3.6,.36,3.2),(.6,-2.8,0,0)),
    timber:("Tow post","rope wood",(.287,.886,.29),(-.828,-3.62,.36,0)),
    roller:("Line roller","canal guide",(.53,.924,.5),(-.755,.726,.36,0)),
    ring:("Tie ring","bronze cleat",(.501,.425,.239),(1.527,-3.24,.36,0)),
    footing:("Bridge footing","stone bearing",(1.16,2,.962),(2.021,1.598,0,0)),
}
route_height=1.282
route=[(0,4),(0,0)]
