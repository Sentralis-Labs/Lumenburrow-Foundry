from source.mesh import box,pot,rod,loft,palette
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","pond","band"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)


palette.extend("772955 b33657 e66570 fab9a1 ffe18a 569e82 316677 3a405b".split())

title="Cozy Lily Pond Bandstand"
category="structure"


def pad(r):
    pot(0,0,0,[(0,.861*r),(.141,r),(.2,.946*r)],25,14)


def lotus(x,y,z,r):
    for j in range(8):
        a=pi*j/4
        rod((x,y,z),(x+r*cos(a),y+r*sin(a),z+r*(.493+.25*(j%2))),.337*r,34+j%2,6)
    bun(x,y,z+r*.423,.464*r,.439*r,36,8)


def platform():
    pad(1.536)
    for j in range(5):
        a=pi*j/4
        lotus(1.313*cos(a),1.313*sin(a),.206,.212)


def light():
    pad(.479)
    rod((0,0,.152),(0,0,1.447),.071,24,8)
    for s in (-1,1):
        loft([[(s*x+r*cos(t),.05+w*sin(t),z) for t in [k*pi/3 for k in range(6)]] for x,r,w,z in [(.046,.042,.062,.725),(.252,.13,.165,.937),(.421,.01,.016,1.134)]],26)
    lotus(0,0,1.395,.433)
    bun(0,0,1.829,.243,.255,36,9)


def pipes():
    pad(.856)
    for j in range(6):
        x=-.55+.22*j
        h=.654+.197*j
        pot(x,0,.194,[(0,.097),(h,.096),(h+.059,.103)],21,8)
        pot(x,0,.249+h,[(0,.064),(.008,.068)],18,8)
    for z in (.409,.673):box(0,-.096,z,1.351,.043,.066,19)


def seat():
    pad(.726)
    pot(0,0,.163,[(0,.251),(.363,.133),(.506,.262)],24,9)
    bun(0,0,.681,.584,.136,26,10)
    for j in range(5):
        a=pi*j/4
        loft([[(radius*cos(a)-w*cos(t)*sin(a)+d*sin(t)*cos(a),radius*sin(a)+w*cos(t)*cos(a)+d*sin(t)*sin(a),z) for t in [-k*pi/4 for k in range(8)]] for radius,w,d,z in [(.404,.084,.077,.651),(.581,.254,.111,1.015),(.671,.141,.072,1.282),(.684,.036,.043,1.354)]],34+j%2)


def harp():
    pad(.827)
    rod((-.547,0,.169),(-.541,0,1.987),.092,19,8)
    rod((-.531,0,1.943),(.626,0,1.512),.093,20,8)
    rod((.621,0,1.515),(-.289,0,.136),.149,18,7)
    for j in range(7):
        x=-.387+j*.127
        rod((x,0,max(.162,.136+(x+.289)*1.51)),(x,0,1.944-(x+.531)*.374),.013,36,5)
    lotus(-.543,0,1.952,.224)


def cattails():
    pad(.647)
    for j in range(5):
        x=-.432+.216*j
        h=.756+.246*((j*3)%5)
        rod((x,0,.163),(x,.113,h),.036,26,6)
        bun(x,.113,h+.106,.088,.197,18,7)
    lotus(.066,-.283,.211,.248)


items={
    platform:("Lotus concert platform","stage",(2.795,.2,2.799),(-3.767,2.713,0,0)),
    light:("Flower glow lamp","lantern",(.781,1.839,.774),(0,2.713,0,0)),
    pipes:("Reed pipe organ","pipes",(1.321,1.245,.427),(3.767,2.713,0,0)),
    seat:("Petal choir seat","bench",(1.219,.879,1.23),(-3.767,-2.713,0,0)),
    harp:("Water lily harp","strings",(1.198,1.69,.583),(0,-2.713,0,0)),
    cattails:("Cattail screen","reeds",(1.051,1.392,.619),(3.767,-2.713,0,0)),
}
route=[(-5.616,0),(5.613,0)]
