"""Orbsilk. The webbed hollows."""
title="Orbsilk   /   The webbed hollows"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("171428 29203a 433455 60516e 70698b b3aacd dee1df 754657 a03b5d e55b52 f9bd63 266064 48b8ab a8f6ce".split())
theme=["fantasy","dungeon"]


def bulb(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(i*pi*2/n),y+d*r*sin(i*pi*2/n),z+v*h) for i in range(n)]
          for r,v in [(.464,0),(1,.479),(.862,.755),(.435,1)]],c)

category="animal"
categories={"eggs":"structure","door":"structure"}


def spiderlegs(w,h,c,pose):
    for s in [-1,1]:
        for j in range(4):
            k=j-1.5
            p=(s*w*.233,k*.194,h*.482)
            q=(s*w*(.716-.123*abs(k)),k*.482,h*(1+.102*k))
            b=(s*w*(1.12-.114*abs(k)),k*.771,h*.263)
            t=(s*w*(1.228-.105*abs(k)),k*.845,h*.069)
            if pose==1:
                q=(q[0],q[1],q[2]*.74)
                b=(b[0],b[1]*.91,b[2])
            if pose==2:
                t=(b[0]*.832,b[1]+.053,t[2])
            rod(p,q,.091*w,c,3)
            rod(q,b,.064*w,c+1,3)
            rod(b,t,.041*w,c,3)
            pot(q[0],q[1],q[2]-.093*w,[(0,.064*w),(.101*w,.112*w),(.176*w,.055*w)],c+2,4)
            pot(t[0],t[1],0,[(0,.028*w),(t[2]+.015,.043*w)],c,3)


def eyes(y,z,w):
    for s in [-1,1]:
        for j in range(3):
            x=s*(.092+j*.089)*w
            r=(.067-j*.012)*w
            rod((x,y+.168*w,z),(x,y+j*.049*w,z+j*.036*w),r,29,7)
        rod((s*.171*w,y+.123*w,z-.083*w),(s*.107*w,y-.007*w,z-.269*w),.051*w,26,5)


def weaver():
    spiderlegs(1.247,1.138,16,0)
    bulb(0,-.272,.248,.464,.489,.646,17)
    bulb(0,.532,.292,.712,.719,1.183,23,10)
    eyes(-.779,.606,1.142)
    for s in [-1,1]:
        for j in range(3):
            bulb(.254*s,.221+.298*j,1.241,.126,.137,.201,25+j%2,5)
    pot(0,.551,1.406,[(0,.244),(.093,.137)],26,6)


def burrow():
    spiderlegs(.973,.712,17,1)
    bulb(0,-.167,.15,.424,.51,.449,16)
    eyes(-.679,.37,1.043)
    for j in range(4):
        w=.628-.059*j
        bulb(0,.077+j*.253,.127,w,.237,.577-j*.046,27+j%2)
        rod((0,.122+j*.253,.599-j*.046),(0,.317+j*.253,.738-j*.046),.086,26,5)


def clutch():
    pot(0,0,0,[(0,.624),(.086,.797),(.143,.526)],20,10)
    for j in range(3):
        x,y=[(-.372,-.164),(.287,-.242),(.014,.314)][j]
        bulb(x,y,.138,.157,.18,.183,17,6)
        bulb(x,y+.13,.126,.172,.177,.265,24,6)
        for s in [-1,1]:
            for k in range(4):
                p=(x+s*.216,y+(k-1.5)*.112,.267)
                rod((x,y,.199),p,.028,18,3)
                rod(p,(x+s*.284,y+(k-1.5)*.127,.11),.023,17,3)
            rod((x+s*.069,y-.099,.237),(x+s*.069,y-.181,.237),.035,29,5)


def eggs():
    pot(0,0,0,[(0,.641),(.18,.547),(.686,.308),(1.621,.211)],19,7)
    for j in range(11):
        a=j*2.4
        r=.461-j*.027
        x,y=r*cos(a),r*sin(a)
        z=.116+j*.132
        bulb(x,y,z,.237,.234,.556,21+j%2,7)
        pot(x,y,z+.203,[(0,.237),(.068,.251)],20,8)


def door():
    pot(0,0,0,[(0,.963),(.204,1.003),(.337,.838)],18,12)
    pot(0,0,.331,[(0,.704),(.017,.704)],16,12)
    for j in range(10):
        a=j*pi/5
        bulb(.839*cos(a),.839*sin(a),.235,.193,.181,.197+j%3*.075,19+j%2,5)
    rod((0,.543,.833),(0,.697,.723),.748,27,12)
    rod((0,.478,.877),(0,.548,.831),.648,17,12)
    for x in [-.163,.163]:bulb(x,.244,.338,.079,.064,.095,29,6)


def moult():
    spiderlegs(.744,.628,19,2)
    bulb(0,-.214,.096,.321,.372,.349,20)
    for s in [-1,1]:
        bulb(s*.226,.249,.119,.183,.477,.367,19)
        rod((s*.136,.076,.431),(s*.319,.586,.487),.043,21)
    for j in range(4):rod((-.093,.147*j,.26),(.093,.147*j,.26),.038,17)


items={
    weaver:("Orb weaver","amber spots",None,(-3.836,1.937,0,0)),
    burrow:("Burrow spider","overlapping plates",None,(0,1.937,0,0)),
    moult:("Hollow moult","split shell",None,(3.836,1.937,0,0)),
    door:("Trapdoor","stone hatch",(1.721,.346,1.706),(-3.07,-2.12,0,0)),
    eggs:("Egg tower","silken sacs",(.843,1.716,.819),(0,-1.962,0,0)),
    clutch:("Hatchlings","nursery clutch",None,(3.836,-1.962,0,0)),
}
route=[(-5,0),(5,0)]
