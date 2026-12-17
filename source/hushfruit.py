"""Hushfruit. An orchard over the clouds."""
title="Hushfruit   /   Cloud orchard"
from source.mesh import box,pot,rod,loft,palette
from math import sin,cos,pi
category="structure"
palette.extend("3c2859 664583 a0609c eb79ae ffa98a ffe693 527390 4eb7ad 88ddba e0eed6 bd6857 844252".split())


def puff(x,y,z,r,c):
    pot(x,y,z,[(0,.424*r),(.278*r,.882*r),(.849*r,r),(1.388*r,.637*r),(1.479*r,.296*r)],c,7)


def fruit(x,y,z,r):
    pot(x,y,z,[(0,.291*r),(.682*r,.917*r),(1.492*r,r),(1.877*r,.236*r)],19,5)
    rod((x,y,z+1.683*r),(x+.286*r,y,z+2.216*r),.117*r,27)
    rod((x,y,z+1.907*r),(x-.951*r,y,z+2.183*r),.241*r,24,5)


def tree():
    pot(0,0,0,[(0,.721),(.428,.439),(2.079,.201),(3.394,.19)],27,9)
    for i in range(15):
        a,b=i*pi/4,(i+1)*pi/4
        rod((.329*cos(a),.329*sin(a),.241+.21*i),(.329*cos(b),.329*sin(b),.451+.21*i),.139,26,5)
    for i in range(6):
        a=i*2.4
        x,y=1.313*cos(a),1.313*sin(a)
        z=2.112+i*.349
        rod((0,0,z-.784),(x,y,z+.219),.131,27,6)
        puff(x,y,z,.816,23+i%2)
        fruit(x,y,z-.529,.327)
    puff(0,0,3.283,1.141,24)


def island():
    pot(0,0,0,[(0,.16),(.604,.502),(1.369,1.331),(1.882,2.357),(2.344,2.263)],17,11)
    pot(0,0,2.219,[(0,2.241),(.159,2.434),(.336,2.234)],23,11)
    for i in range(11):
        x,y=cos(i*pi*2/11),sin(i*pi*2/11)
        puff(2.023*x,2.023*y,1.394,.482+.117*sin(i*4),25)
        rod((1.428*x,1.428*y,1.928),(.926*x,.926*y,.688+.322*cos(i)),.101,18,5)


def catcher():
    pot(0,0,0,[(0,.458),(.167,.421),(.428,.121),(1.033,.16)],26)
    for i in range(10):
        a,b=i*pi/5,(i+1)*pi/5
        x,y=.914*cos(a),.914*sin(a)
        rod((0,0,.834),(x,y,1.816),.046,21)
        rod((x,y,1.816),(.914*cos(b),.914*sin(b),1.816),.048,27)
    pot(0,0,.903,[(0,.101),(.916,.901),(.921,.853),(.156,.14)],25,10)
    fruit(0,0,1.232,.327)


def buds():
    for i in range(5):
        a=i*pi*.4
        x,y=.361*cos(a),.361*sin(a)
        h=.346+.18*sin(i*4)
        puff(x,y,0,.278,25)
        rod((x,y,.114),(1.124*x,1.124*y,h+.336),.052,23)
        puff(1.124*x,1.124*y,h+.279,.182,20+i%2)
    puff(0,0,0,.348,24)


def vine():
    for s in [-1,1]:
        x=.451*s
        puff(x,0,0,.214,23)
        for i in range(8):
            y=.074*cos(i*2.634)
            z=.306*i+.224
            rod((x,y,z),(x,.074*cos((i+1)*2.634),z+.306),.071,23,6)
            rod((x,y,z),(x+.226*s,y,z+.191),.092,24,5)
            if s==1:
                rod((-x,y,z),(x,y,z),.062,26,7)
    rod((-.451,-.047,2.661),(.451,-.047,2.661),.077,26,7)


def basket():
    pot(0,0,0,[(0,.38),(.147,.426),(.649,.561),(.688,.479),(.22,.312)],26,10)
    for i in range(10):
        x,y=cos(i*pi/5),sin(i*pi/5)
        rod((.378*x,.378*y,.063),(.563*x,.563*y,.661),.031,21)
        if i%2==0:
            rod((.539*x,.539*y,.606),(0,0,1.629),.021,27)
    for i in range(4):
        fruit(.244*cos(i*pi/2),.244*sin(i*pi/2),.397,.201)
    puff(0,0,1.586,.117,21)


items={
    island:("Cloudstone","floating terrace",(3.578,2.553,3.549),(-3.196,.441,0,0)),
    tree:("Coil pear","spiral trunk",(.739,3.274,.753),(-3.196,.441,2.555,0)),
    vine:("Tendril ladder","hanging steps",None,(-2.727,-1.913,0,0)),
    catcher:("Silk funnel","fall catcher",(1.173,1.587,1.151),(2.247,1.963,0,0)),
    buds:("Cloud bells","nectar buds",None,(1.374,-1.749,0,0)),
    basket:("Tethered harvest","fruit carrier",(.942,.69,.924),(3.317,-1.137,0,0)),
}
route=[(0,3.341),(0,-3.441)]
