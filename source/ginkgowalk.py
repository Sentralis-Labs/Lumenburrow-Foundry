"""Ginkgowalk. Street trees in late autumn."""
title="Ginkgowalk   /   Fan leaves"
from source.mesh import box,pot,rod,loft,palette
from math import pi,cos,sin
palette.extend("292635 503637 785041 9c6b4b b35725 d17e22 e8a222 f7c531 f9e068 f7ef9e 364252 506373 84949b a4b1ae 366966 779544".split())
theme=["urban","autumn"]

category="vegetation"


def crown(x,y,z,r,c):
    pot(x,y,z,[(0,.269*r),(.373*r,r),(.757*r,r*.806),(.954*r,.394*r)],c,5)


def fork():
    pot(0,0,0,[(0,.452),(.391,.253),(2.44,.161)],17,7)
    for j in range(4):
        a=pi*j/2+.217
        x,y=1.029*cos(a),1.029*sin(a)
        z=2.441+j*.369
        rod((0,0,1.623+.112*j),(x,y,z+.219),.162-j*.014,18,5)
        crown(x,y,z,1.221-.061*j,21+j)
    crown(0,0,3.773,1.043,23)


def young():
    pot(0,0,0,[(0,.152),(.322,.098),(2.467,.048)],18,6)
    for i in range(5):
        a=i*2.4
        x,y=.372*cos(a),.372*sin(a)
        z=1.236+.302*i
        rod((0,0,z-.364),(x,y,z+.087),.052,19)
        crown(x,y,z,.712-i*.073,21+i%4)


def wind():
    pot(0,0,0,[(0,.386),(.369,.159)],17,5)
    path=[(0,0,.224),(-.437,0,1.24),(.171,.08,2.04),(1.926,.07,2.464)]
    for i,(p,q) in enumerate(zip(path,path[1:])):rod(p,q,.219-.049*i,18,5)
    for i in range(4):
        x=i*.937-.754
        y=.313*(-1)**i
        z=2.046+i*.067
        rod((-.227,0,1.68),(x,y,z+.192),.102,19)
        crown(x,y,z,1.011-i*.058,22+i%3)


def leaf(x,y,z,t,c):
    def ring(h):
        return [(x+d*cos(t+a),y+d*sin(t+a),z+h+.09*d) for a,d in [(-.57,.36),(-.278,.43),(.019,.452),(.374,.414),(.57,.36),(0,.021)]]
    loft([ring(0),ring(.017)],c)


def spray():
    pot(0,0,0,[(0,.046),(.469,.029)],18,5)
    for i in range(7):
        t=i*2.4
        x,y=.176*cos(t),.176*sin(t)
        z=.165+i*.068
        rod((0,0,z-.125),(x*1.25,y*1.25,z+.018),.021,19)
        leaf(x,y,z,t,21+i%5)

def fruit():
    pot(0,0,0,[(0,.058),(.519,.024)],18,5)
    for i in range(4):
        t=i*1.57
        x,y=.214*cos(t),.214*sin(t)
        rod((0,0,.421),(x,y,.318),.023,19)
        pot(x,y,.109,[(0,.058),(.107,.134),(.219,.061)],20+i%3,5)
        rod((0,0,.437+i*.014),(.129*cos(t+.273),.129*sin(t+.273),.477+i*.014),.01,19)
        leaf(.054*cos(t),.054*sin(t),.457+i*.014,t+.54,23+i%2)


def drift():
    pot(0,0,0,[(0,.521),(.046,.486),(.081,.151)],20,7)
    for i in range(12):
        t=2.4*i
        r=.103+.027*i
        leaf(r*cos(t),r*sin(t),.071-.003*i,t-.497,21+i%5)


items={
    fork:("Forked ginkgo","broad crown",(.483,2.538,.488),(-5.217,2.361,0,0)),
    young:("Young ginkgo","street standard",(.19,2.331,.189),(0,2.361,0,0)),
    wind:("Wind ginkgo","swept limbs",(.683,1.92,.352),(4.274,2.361,0,0)),
    spray:("Fan spray","leaf cluster",None,(-3.866,-1.789,0,0)),
    fruit:("Golden sprig","fruit stems",None,(0,-1.789,0,0)),
    drift:("Leaf drift","pavement scatter",None,(3.866,-1.789,0,0)),
}
route=[(-6,0),(6,0)]
