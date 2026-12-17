"""Trailhorn. Snail caravan."""
title="Trailhorn   /   Moss merchants"
from source.mesh import box,rod,pot,palette,loft
from math import pi,sin,cos
palette.extend("262139 442c3a 733740 9d5041 cd7541 e8ad5c ffde8c 1f4851 2b7774 65a478 a9bd6c e4da82 823b63 b05d6b ec976e".split())
theme=["fantasy","woodland"]


def spiral(x,y,z,r,c):
    def p(j):
        a=j*.562
        w=r*(.054+.044*j)
        return x+w*cos(a),y,z+w*sin(a)
    for j in range(19):rod(p(j),p(j+1),r*(.029+j*.002),c,3)

category="animal"


def body(x,y,r,h,c,length):
    loft([[(x+w*r*cos(j*pi/5),y+r*d*sin(j*pi/5),r*z) for j in range(10)]
          for w,d,z in [(.821,.344,0),(.873,.414,.111)]],c)
    loft([[(x+r*u,y+r*w*cos(i*pi/4),r*(v+z*sin(i*pi/4))) for i in range(8)]
          for u,w,v,z in [(-1.338,.224,h,.242),(-1.076,.38,h,.341),
                          (-.664,.417,.326,.301),(.082,.526,.283,.282),
                          (length*.571,.371,.244,.229),(length,.034,.124,.094)]],c)
    for s in [-1,1]:
        p=(x-r*1.154,y+s*r*.198,r*(h+.183))
        q=(x-r*1.355,y+s*r*.341,r*(h+.613))
        rod(p,q,.047*r,c+1,5)
        pot(q[0],q[1],q[2]-.088*r,[(0,.058*r),(.099*r,.114*r),(.188*r,.062*r)],27,6)
        rod((q[0]-.057*r,q[1],q[2]),(q[0]-.121*r,q[1],q[2]),.053*r,16,6)
        rod((x-1.282*r,y+s*.14*r,h*r),(x-1.546*r,y+s*.299*r,(h+.041)*r),.034*r,c+1)


def shell(x,y,z,r,c,n=12):
    loft([[(x+w*r*cos(2*pi*i/n),y+v*r,z-w*r*sin(2*pi*i/n)) for i in range(n)]
          for w,v in [(.677,-.632),(.94,-.386),(1,0),(.94,.386),(.677,.632)]],c)
    for s in [-1,1]:
        rod((x,y+s*.591*r,z),(x,y+s*.68*r,z),.693*r,c+1,n)
        spiral(x,y+s*.684*r,z,.667*r,22)


def rider():
    body(0,0,1,.793,24,1.593)
    shell(.116,0,1.05,.764,18)
    box(.117,0,1.827,.731,.762,.151,17)
    box(.419,0,1.985,.116,.769,.241,20)
    for y in [-.413,.413]:
        rod((-.161,y,1.811),(-.264,y,1.052),.053,17)
        box(-.27,y,1.062,.264,.146,.061,21)


def scout():
    body(0,0,.817,1.176,25,1.998)
    for i in range(5):
        x=.082+.272*i
        z=.729+i*.124
        r=.548-.099*i
        rod((x-.19,0,z-.079),(x+.178,0,z+.079),r,28+i%3,9)
        rod((x+.101,0,z+.048),(x+.147,0,z+.067),r+.024,21,9)


def pack():
    body(0,0,1.137,.662,23,1.918)
    shell(.278,0,1.047,.823,28,10)
    for s in [-1,1]:
        box(.277,s*.691,1.126,.986,.388,.712,19)
        for z in [.841,1.399]:box(.277,s*.691,z,1.034,.445,.096,17)
        for x in [-.044,.561]:
            rod((x,0,1.796),(x,s*.769,1.441),.057,21)
            box(x,s*.891,1.134,.088,.063,.708,21)


def guard():
    body(0,0,1.067,.72,24,1.611)
    shell(.195,0,1.062,.701,16,10)
    for i in range(7):
        a=.179+i*.46
        x=.195+.612*cos(a)
        z=1.062+.612*sin(a)
        loft([[(x+d*cos(a)-r*sin(a)*cos(t),-r*sin(t),z+d*sin(a)+r*cos(a)*cos(t))
               for t in [j*pi*.4 for j in range(5)]]
              for d,r in [(0,.153),(.184,.118),(.464,.013)]],21)
    pot(-1.274,0,1.032,[(0,.441),(.176,.28)],18,8)


def sleeper():
    pot(0,0,0,[(0,.578),(.167,.758),(.327,.516)],25,10)
    shell(.081,0,.893,.685,19)
    rod((-.458,0,.375),(-.789,0,.295),.289,24,8)
    for s in [-1,1]:
        rod((-.789,0,.307),(-.871,s*.307,.236),.065,25,6)


def trail():
    for i in range(3):
        x=.873*i-.88
        y=.366*(i%2)
        r=.278+i*.053
        pot(x,y,0,[(0,r*.763),(r*.466,r)],24,6)
        bulbz=r*.901
        rod((x,y-r*.53,bulbz),(x,y+r*.53,bulbz),r*.707,18+i,8)
        for s in [-1,1]:
            rod((x-r*.701,y,r*.239),(x-r*1.189,y+s*r*.29,r*1.091),.024,25)
            pot(x-r*1.189,y+s*r*.29,r,[(0,.042),(.057,.061),(.092,.041)],27,5)
            rod((x,y+s*r*.519,bulbz),(x,y+s*r*.603,bulbz),r*.356,22,7)


items={
    rider:("Saddle snail","stirrup pair",None,(-4.032,1.843,0,0)),
    pack:("Pack hauler","cedar panniers",None,(0,1.843,0,0)),
    scout:("Scout","conical shell",None,(4.032,1.843,0,0)),
    guard:("Thorn guard","horned shell",None,(-4.032,-1.794,0,0)),
    sleeper:("Sleeper","withdrawn foot",None,(0,-1.794,0,0)),
    trail:("Juvenile trail","hatchling line",None,(4.032,-1.794,0,0)),
}
route=[(-6,0),(6,0)]
