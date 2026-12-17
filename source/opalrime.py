"""Opalrime. Travertine winter springs."""
title="Opalrime   /   Hot springs"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("372830 703c34 ba603c dd9454 ffd497 374351 5c7184 a6becc d7eaf0 fffaff 388980 86d6bf".split())
category="structure"


def rim(x,y,h,r):
    def ring(z,b):
        return [(x+r*b*cos(i*pi/10),y+r*b*.676*sin(i*pi/10),z) for i in range(20)]
    loft([ring(z,b) for z,b in [(0,.934),(h*.68,1),(h,.983),(h+.029,.849),(h-.24,.763)]],24)
    loft([ring(z,b) for z,b in [(h-.212,.768),(h-.057,.812)]],27)
    loft([ring(z,b) for z,b in [(h*.449,.983),(h*.529,1.009)]],23)
    for i in range(7):
        a=i*2.381
        box(x+r*.543*cos(a),y+r*.321*sin(a),h-.055,r*.169,.044,.012,25)


def pools():
    rim(-.419,1.125,1.14,1.579)
    rim(1.217,.009,.733,1.112)
    rim(-.636,-.697,.417,1.319)


def runoff():
    for i in range(6):
        h=.173*(i+1)
        y=(i-2.5)*.337
        box(0,y,h/2,1.393,.337,h,23 if i%2 else 24)
        box(0,y,h,1.381,.334,.029,25)
        for s in [-1,1]:
            box(s*.622,y,h+.012,.151,.337,.073,27)
            box(s*.622,y-.164,h-.073,.137,.05,.152,26)


def crust():
    for i,(x,y,r) in enumerate([(0,0,.795),(.829,.296,.555),(-.529,-.526,.338)]):
        pot(x,y,0,[(0,r*.758),(r*.479,r),(r*1.239,r*.609)],21+i,7)
        pot(x,y,r*.921,[(0,r*.811),(.392*r,r*.741),(.548*r,r*.361)],25,7)
        for j in range(3):
            a=-j*.897
            pot(x+.767*r*cos(a),y+.767*r*sin(a),r*.489,[(0,.013),(r*.602,.098)],24,5)


def fissure():
    pot(0,0,0,[(0,.834),(.113,.761),(.196,.441),(.241,.326),(.079,.217)],22,10)
    pot(0,0,.114,[(0,.263),(.049,.249)],26,9)
    for i in range(3):
        x=i*.163-.163
        loft([[(x+.142*sin(j*1.55+i)+r*cos(k*pi/3),.11*cos(i)+r*sin(k*pi/3),.151+j*.314) for k in range(6)] for j,r in enumerate([.043,.096,.039,.143,.074,.016])],25-i%2)

def fan():
    pot(0,0,0,[(0,.659),(.19,.497),(.276,.218)],22,8)
    for j in range(11):
        a=.231*(j-5)
        x=1.352*sin(a)
        h=1.459*cos(a)+.16*sin(j*4)
        rod((x*.197,0,.166),(x,.073*sin(j),h),.154,26+j%2,6)
        rod((x*.918,.067*sin(j),h*.921),(x*1.082,.082*sin(j),h*1.082),.158,24,6)


def soak():
    rim(0,0,.489,1.112)
    for i in range(4):
        box(0,.418+i*.127,.543,1.39,.12,.082,19-i%2)
    for s in [-1,1]:
        box(.577*s,.618,.251,.151,.562,.502,17)


items={
    pools:("Travertine bowls","thermal terraces",None,(0,0,0,0)),
    crust:("Capped granite","icicle boulders",(1.74,.857,1.005),(-3.1,2.75,0,0)),
    runoff:("Glazed runoff","spring steps",None,(-2.952,1.125,0,-90)),
    fissure:("Steam curls","vent plume",None,(1.867,1.756,0,0)),
    fan:("Malachite blades","mineral fan",(2.334,.85,.35),(-.472,2.731,0,0)),
    soak:("Foot basin","spring seat",None,(3.448,-1.121,0,0)),
}
proxies={"runoff":[proxy(0,.0865*(i+1),(.0+2.5-i)*.337,1.388,.173*(i+1),.337) for i in range(6)]}
route=[(-5.97,-1.125),(-4.34,-1.125)]
