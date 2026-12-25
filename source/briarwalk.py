"""Climbing Rose Garden. Rose-covered timber supports frame the path."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("39243a 66393e a6553b d08555 f0b46e ffe4ad 833454 c53550 f16a69 ffa38b 234f43 367559 69a459 b2c654 4aa294 90d5ac".split())
theme=["cozy","village","flowers"]


def rose(x,y,z,r,c):
    pot(x,y,z,[(0,r*.38),(r*.92,r),(r*1.48,r*.709)],c,5)
    pot(x,y-r*.334,z+r*.706,[(0,r*.603),(r*.883,r*.427)],c+1,4)


def spray(x,y,z,r,c):
    pot(x,y,z-r*.58,[(0,r*.434),(r*.617,r),(r*1.24,r*.479)],c,5)


def flower(x,y,z,r,c):
    rod((x,y,z),(x,y,z+1.3*r),.016,26)
    rose(x,y,z+r,r,c)

title="Climbing Rose Garden"
category="structure"
categories={"standard":"vegetation","bank":"vegetation","planter":"furniture"}


def arch():
    for s in (-1,1):
        x=s*1.204
        for t in (-1,1):
            box(x,.366*t,1.119,.123,.133,2.238,18)
            box(x,.366*t,.163,.213,.211,.326,17)
        for i in range(6):
            box(x,0,.419+i*.321,.093,.843,.082,20)
        for j in range(4):
            a=x+.066*(-1)**j
            z=.479+j*.496
            spray(a,-.391,z,.372,26+j%3)
            rose(a,-.622,z-.018,.14,22+j%3)
        for j in range(5):
            def p(i):
                a=(s*i+5)*pi/10
                return (1.204*cos(a),2.208+.581*sin(a))
            a,b=p(j),p(j+1)
            for t in (-1,1):
                rod((a[0],.366*t,a[1]),(b[0],.366*t,b[1]),.089,18,4)
            if j or s==1: box(a[0],0,a[1],.117,.822,.074,20)
            if j==2:
                spray(a[0],-.351,a[1],.294,27)
                rose(a[0],-.53,a[1],.152,23)
    spray(0,-.351,2.798,.382,28)
    rose(0,-.604,2.793,.181,24)


def obelisk():
    for x,y in [(-.486,-.355),(.486,-.355),(0,.512)]:
        box(x,y,.083,.197,.182,.166,17)
        rod((x,y,.095),(0,0,2.469),.058,19,5)
    rod((0,0,.365),(0,0,2.486),.034,26)
    for j in range(8):
        a=j*2.19
        r=.366-j*.041
        x,y=r*cos(a),r*sin(a)
        z=.432+.253*j
        rod((0,0,z),(x,y,z),.059,26)
        spray(x,y,z,.414-j*.021,26+j%3)
        rose(x,y-.233+j*.009,z,.164,22+j%3)
    pot(0,0,2.418,[(0,.108),(.122,.149),(.287,.021)],20,7)


def espalier():
    for x in (-1.018,0,1.018):
        box(x,0,.824,.102,.117,1.648,18)
        pot(x,0,1.643,[(0,.084),(.141,.026)],20,6)
    for j in range(3):
        z=.39+j*.486
        box(0,0,z,2.16,.079,.074,19)
        for i in range(5):
            x=(i-2)*.399
            spray(x,-.052,z,.307,26+(i+j)%3)
            if (i+j)%2==0:
                rose(x,-.247,z,.147,22+j)


def standard():
    pot(0,0,0,[(0,.161),(.17,.058),(1.432,.049)],17,6)
    spray(0,0,1.45,.617,27)
    for j in range(4):
        a=j*pi/2+.38
        rose(.421*cos(a),.421*sin(a),1.473,.187,22+j%3)


def bank():
    for i in (-1,0,1):
        x=i*.51
        pot(x,0,0,[(0,.161),(.252,.462),(.494-.133*i,.262)],27+i,6)
        rose(x,-.257,.361-.072*i,.164,23+i)
    rose(-.294,.163,.462,.141,23)


def planter():
    pot(0,0,0,[(0,.267),(.099,.29),(.562,.441),(.619,.437)],18,8)
    pot(0,0,.548,[(0,.471),(.097,.471)],20,8)
    for j in range(5):
        a=j*pi*.4
        x,y=.294*cos(a),.294*sin(a)
        spray(x,y,.711,.331,26+j%3)
        rose(x*1.37,y*1.37,.787,.145,22+j%3)


items={
    arch:("Climber arch","paired ribs",None,(-3.984,0,0,90)),
    obelisk:("Spiral obelisk","tapering frame",(1.018,2.502,.99),(-1.318,2.142,0,0)),
    espalier:("Rose lattice","tiered trellis",(2.169,1.657,.426),(2.183,2.323,0,0)),
    standard:("Standard rose","round crown",(.241,1.672,.241),(-1.796,-1.874,0,0)),
    bank:("Trailing bank","ground cover",(1.788,.481,.816),(.601,-1.647,0,0)),
    planter:("Patio roses","terracotta urn",(.894,.913,.894),(3.144,-1.911,0,0)),
}
proxies={"arch":[proxy(s*1.204,1.151,0,.548,2.302,1.109) for s in (-1,1)]+[proxy(0,2.623,0,2.46,.681,1.113)]}
route=[(-5.651,0),(4.639,0)]
