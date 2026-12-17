"""Goldcurrent. Cold water kelp and reef life."""
title="Goldcurrent   /   Forest below"
from source.mesh import pot,rod,loft,palette
from math import pi,sin,cos
palette.extend("233349 3e535c 63787b 224f51 277864 87a846 b5bb51 dfaa44 984433 dc6044 ffad66 7f4366 bf5883 f69a93".split())
category="vegetation"
theme=["nature","marine"]


def ribbon(x,y,z,a,r,h,w,c):
    def p(u,v,t):
        return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z+t
    loft([[p(u+d,v*b,t) for d,v in [(-.021,-1),(.021,-1),(.021,1),(-.021,1)]]
          for u,t,b in [(0,0,.032),(.6*r,.73*h,w),(r,h,.019)]],c)


def giant():
    pot(0,0,0,[(0,.397),(.263,.218)],17,6)
    rod((0,0,.172),(0,0,3.268),.075,19,6)
    for i in range(11):
        ribbon(0,0,.294+i*.291,i*2.41,.693+.097*(i%3),.766+.139*(i%2),.185,20+i%4)
    pot(0,0,3.185,[(0,.145),(.247,.085)],23,6)


def palm():
    pot(0,0,0,[(0,.315),(.191,.105),(1.127,.066)],20,7)
    for i in range(10):
        ribbon(0,0,1.074,i*pi/5,.872-.106*(i%3),.265+.37*(i%3),.152,21+i%3)


def holdfast():
    for i in range(8):
        a=i*pi/4
        x,y=cos(a),sin(a)
        p=(.48*x,.48*y,.261+.089*(i%3))
        rod((0,0,.231),p,.086,19)
        rod(p,(.774*x,.774*y,.089),.063,20+i%2)
    pot(0,0,0,[(0,.364),(.21,.232),(.812,.086)],19,6)
    ribbon(0,0,.711,1.9,.456,.313,.143,22)


def drift():
    rod((-.818,0,.065),(.742,0,.065),.065,19,6)
    for j in range(9):
        x=-.753+j*.171
        ribbon(x,0,.074,(-1)**j*.916,.544+.129*(j%3),.113+.046*(j%2),.119,21+j%3)


def sponge():
    pot(0,0,0,[(0,.577),(.181,.464)],17,7)
    for i in range(5):
        a=i*pi*.4
        x,y=.314*cos(a),.314*sin(a)
        h=.476+.188*((i*3)%5)
        pot(x,y,.063,[(0,.142),(h-.159,.118),(h,.191)],24+i%3,6)
        pot(x,y,h+.06,[(0,.122),(.008,.122)],16,6)


def anemone():
    pot(0,0,0,[(0,.534),(.211,.437),(.309,.283)],18,7)
    pot(0,0,.276,[(0,.182),(.215,.304)],27,8)
    for i in range(11):
        a=i*2*pi/11
        ribbon(.173*cos(a),.173*sin(a),.444,a,.234+.12*(i%2),.267+.059*(i%3),.071,28+i%2)


items={
    giant:("Giant kelp","long stipe",None,(-2.567,1.815,0,0)),
    palm:("Sea palm","radial fronds",None,(0,1.835,0,0)),
    holdfast:("Tangled holdfast","kelp roots",None,(2.561,1.836,0,0)),
    drift:("Drift frond","detached kelp",None,(-2.567,-1.695,0,0)),
    sponge:("Tube colony","chimney sponges",None,(0,-1.695,0,0)),
    anemone:("Rose anemone","reef rock",None,(2.561,-1.695,0,0)),
}
route=[(-3,0),(3,0)]
