"""Greywold. Faceted moor stones and hammered brass inlay."""
from math import sin, cos, tau
from source.mesh import rod, pot, loft, box, palette
from source.collision import box as proxy

palette.extend("454950 666a6d 838586 949895 737950 919659 b48c51".split())
title="Greywold   /   Windward stones"
category="structure"
sides=(-1,1)


def slab(x,y,z,w,d,h,c,lean=0):
    outline=[(-.81,-1),(.62,-1),(1,-.67),(1,.61),(.69,1),(-.58,1),(-1,.51),(-1,-.59)]
    loft([[(x+w*a*r/2+t*lean,y+d*b*r/2,z+h*t) for a,b in outline]
           for t,r in [(0,.93),(.15,1),(.79,.96),(1,.81)]],c)


def dolmen():
    for i in sides:
        slab(1.086*i,0,0,.67,.867,2.259,17,-i*.056)
        slab(1.07*i,0,0,.81,.936,.29,20)
        for j in range(3):
            box(i*1.056,-.422,1.931-.141*j,.048+.065*j,.057,.061,22)
    slab(0,0,2.212,3.013,.939,.564,18,.084)
    slab(-.488,.086,2.728,1.532,.711,.109,20)


def spiral():
    slab(0,0,0,1.22,.614,1.907,17)
    slab(-.027,0,0,1.335,.773,.285,20)
    def dot(j):
        a=j*tau/17
        r=.046+.0098*j
        return (r*cos(a),-.303,1.018+r*sin(a))
    for j in range(42):
        rod(dot(j),dot(j+1),.033,22,6)
    for j in range(3):
        box(.121*(j-1),-.279,1.641,.051,.089,.154 if j==1 else .073,21)


def seat():
    slab(0,0,0,1.097,.683,.37,16)
    slab(0,-.024,.336,1.462,.797,.198,19)
    slab(0,.291,.489,1.361,.251,.654,17,.062)
    for i in sides:
        slab(.61*i,0,.487,.219,.569,.24,18)
        slab(.617*i,0,.709,.203,.51,.043,21)
    for j in range(5):
        box((j-2)*.141,.168,.877,.058,.063,.285-abs(j-2)*.077,22)


def cleft():
    for i in sides:
        w=.318+.081*i
        h=2.364-.321*i
        loft([[(i*(w+.04)+t*.156+x*w*r,y*r*.384,t*h)
               for x,y in [(-1,-.57),(-.7,-1),(.73,-1),(1,-.67),(1,.78),(.54,1),(-.59,1),(-1,.72)]]
              for t,r in [(0,1),(.489,.97),(.902,.74),(1,.22)]],17 if i==1 else 18)
    slab(0,0,0,1.573,.982,.212,16)
    slab(-.451,-.361,.101,.806,.472,.311,20)


def tor():
    slab(0,0,0,1.528,1.19,.521,16,-.153)
    slab(-.131,.016,.478,1.033,.887,.451,17,.213)
    slab(.068,.011,.88,.623,.578,.399,18)
    slab(.065,0,1.243,1.779,.939,.525,17,-.154)
    slab(-.133,0,1.721,1.284,.821,.179,20)
    slab(-.39,.062,1.853,.558,.588,.187,19)


def basin():
    pot(0,0,0,[(0,.446),(.156,.437),(.194,.276),(.663,.228)],17,8)
    pot(0,0,.55,[(0,.265),(.1,.295)],22,8)
    pot(0,0,.64,[(0,.254),(.206,.544),(.299,.551)],19,10)
    pot(0,0,.939,[(0,.448),(.014,.441)],11,10)
    for j in range(10):
        a=tau*j/10
        b=a+tau/10
        loft([[(r*cos(t),r*sin(t),h) for r,t in [(.464,a),(.552,a),(.552,b),(.464,b)]]
              for h in (.918,1.006)],18 if j%2 else 17)


items={
    dolmen:("Lintel stones","arch entrance",None,(0,1.135,0,0)),
    spiral:("Spiral stone","carved glyph",(1.17,1.83,.595),(-2.659,1.03,0,22)),
    seat:("Ceremonial seat","throne moss",(1.372,.558,.754),(-1.493,-.969,0,22)),
    cleft:("Split monolith","crack spire",(1.261,2.44,.772),(2.124,1.462,0,12)),
    tor:("Balanced tor","rock weathered",(1.435,1.844,1.039),(3.018,-1.134,0,-15)),
    basin:("Offering basin","pool shrine",(.849,.987,.854),(.953,-1.332,0,0)),
}
proxies={"dolmen":[proxy(i*1.06,1.113,0,.691,2.226,.876) for i in sides]
                  +[proxy(0,2.529,0,3.054,.623,.931)],
         "seat":[proxy(0,.259,0,1.43,.518,.76),proxy(0,.83,-.291,1.347,.625,.235)]}
route=[(0,2.192),(0,-2.124)]
