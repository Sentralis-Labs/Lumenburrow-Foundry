"""Dewsnare. Small wetland traps and blooms."""
title="Dewsnare   /   Amber bog"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("292136 452636 7e2c44 a53f4e d5575b f59676 ffc150 ffe9a1 1b403b 315645 528040 8eb040 c5da5b 9961a5 e3a2cb".split())
theme=["nature","fantasy"]
category="vegetation"


def rosette(n,r,h,c):
    pot(0,0,0,[(0,.093),(.096,.057)],24,6)
    for j in range(n):
        a=j*2*pi/n
        loft([[(r*(u*cos(a)-v*sin(a)),r*(v*cos(a)+u*sin(a)),.063+h*u+z)
               for u,v in [(0,0),(.74,-.297),(1,0),(.74,.297)]] for z in [0,.031]],c+j%2)


def roundleaf():
    rosette(5,.346,.036,26)
    for j in range(5):
        a=j*2*pi/5
        x,y=.249*cos(a),.249*sin(a)
        pot(x,y,.107,[(0,.048),(.04,.116)],19,5)
        for k in range(2):
            u,v=x+.081*cos(k*2.09),y+.081*sin(k*2.09)
            box(u,v,.179,.031,.032,.082,21)


def forked():
    pot(0,0,0,[(0,.089),(.161,.049)],25,7)
    for i in range(4):
        a=i*pi*.5
        p=(.223*cos(a),.223*sin(a),.352+i*.061)
        rod((0,0,.097),p,.027,26)
        for s in [-1,1]:
            q=(.347*cos(a+s*.38),.347*sin(a+s*.38),p[2]+.185)
            rod(p,q,.031,19)
            pot(q[0],q[1],q[2]-.023,[(0,.047),(.063,.029)],21,4)


def pitchers():
    rosette(3,.454,.138,25)
    for i in range(2):
        a=i*pi
        x,y=.166*cos(a),.166*sin(a)
        h=.598+.341*i
        pot(x,y,0,[(0,.061),(h*.67,.079),(h,.145),(h,.09),(h-.179,.057)],26+i%2,6)
        pot(x,y,h-.035,[(0,.149),(.071,.166),(.071,.11),(.017,.092)],19,6)
        rod((x,y+.117,h),(x,y+.194,h+.154),.059,27)


def snap():
    rosette(4,.284,.103,25)
    for j in range(3):
        a=j*2.094
        x,y=.235*cos(a),.235*sin(a)
        z=.224+j*.107
        rod((0,0,.054),(x,y,z),.031,26)
        for s in [-1,1]:
            p=(x+.115*s,y,z+.129)
            rod((x,y,z),p,.111,20,5)
            rod((x+.151*s,y,z+.116),(x+.104*s,y,z+.224),.027,28)


def butter():
    rosette(8,.383,.076,27)
    for j in range(2):
        x,y,z=(-.159,.153,.608) if j else (.166,-.132,.428)
        rod((0,0,.074),(x,y,z),.019,25)
        for i in range(5):
            a=i*pi*.4
            rod((x,y,z),(x+.126*cos(a),y-.038,z+.126*sin(a)),.069,29+i%2)
        box(x,y-.066,z,.069,.049,.077,23)


def spray():
    pot(0,0,0,[(0,.114),(.073,.088)],24,5)
    rod((0,0,.041),(.097,0,.815),.025,26)
    for i in range(5):
        s=(-1)**i
        h=.258+.122*i
        p=(.13*h+.151*s,-.047,h+.057)
        rod((.117*h,0,h),p,.016,25)
        rod(p,(p[0],-.164,h+.037),.087,22,6)
        box(p[0],-.109,h+.12,.096,.074,.094,23)


items={
    roundleaf:("Round leaf sundew","sticky rosette",None,(-1.73,1.066,0,0)),
    forked:("Forked sundew","dew tips",None,(0,1.066,0,0)),
    pitchers:("Trumpet stand","upright pitchers",None,(1.73,1.066,0,0)),
    snap:("Flytrap","spring jaws",None,(-1.73,-1.011,0,0)),
    butter:("Butterwort","violet blooms",None,(0,-1.011,0,0)),
    spray:("Bladderwort","yellow spray",None,(1.73,-1.011,0,0)),
}
route=[(-3,0),(3,0)]
