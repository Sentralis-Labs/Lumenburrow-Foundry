"""Runwood. Stepping stones, log walks and brook banks."""
from math import cos, sin, tau
from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy

palette.extend("495963 747875 9f9984 486352 84a05e 42979d 93dacc e3eebf".split())
title = "Runwood   /   Brook crossing"
category = "structure"
sides=(-1,1)


def path():
    for j in sides:
        box(0,.804*j,.076,1.47,.219,.152,1)
    for j in range(5):
        x=(j-2)*.26
        loft([[(x+w*i,k*.998,z) for i,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for w,z in [(.052,.149),(.127,.294),(.118,.414)]],1 if j%2 else 2)
        box(x,.017,.417,.204,1.926,.006,3)
        for i in sides:
            pot(x,i*.801,.42,[(0,.026),(.008,.024)],5,6)


def stones():
    for j in (-1,0,1):
        x=.112 if j else -.086
        pot(x,j*.69,0,[(0,.391),(.286,.371),(.414,.334)],17,8)
        pot(x,j*.69,.414,[(0,.334),(.006,.319)],18,8)
        for i in sides:
            pot(x+i*.302,j*.69+.148*i,.132,[(0,.107),(.16,.069)],20,6)


def stumps():
    for j in (-1,0,1):
        x=j*.152
        pot(x,j*.69,0,[(0,.369),(.183,.32),(.405,.302)],1,10)
        pot(x,j*.69,.405,[(0,.279),(.015,.278)],3,10)
        pot(x,j*.69,.42,[(0,.174),(.003,.174)],2,8)
        pot(x,j*.69,.423,[(0,.149),(.003,.149)],4,8)
        for a in range(4):
            u,v=cos(tau*a/4+.392),sin(tau*a/4+.392)
            rod((x+.341*u,j*.69+.341*v,.063),(x+.281*u,j*.69+.281*v,.295),.041,0)


def cascade():
    for x,y,r,h in [(-.79,.22,.521,1.102),(.78,.22,.481,1.34),(0,.476,.632,1.264),(.693,-.318,.432,.596),(-.603,-.31,.357,.5)]:
        pot(x,y,0,[(0,r),(h*.73,r*.96),(h,r*.674)],16 if h>1 else 17,7)
        pot(x,y,h,[(0,r*.68),(.093,r*.521)],19,7)
    for i in range(4):
        x=(i-1.5)*.177
        rod((x,.379,1.429),(x,-.241,1.237),.144,21 if i%2 else 22)
        rod((x,-.237,1.247),(x,-.563,.177),.147,21 if i%2 else 22)
        pot(x,-.604,.043,[(0,.199),(.186,.121)],23,7)
    for i in sides:
        pot(i*.416,-.814,0,[(0,.222),(.141,.156)],22,6)


def dam():
    for i in sides:
        pot(i*.783,0,0,[(0,.336),(.302,.301),(.452,.163)],17,7)
    for i,c in enumerate((1,0,2)):
        y,z=(-.215+.379*i,.189) if i<2 else (0,.446)
        rod((-1.17,y,z),(1.187,y+.072,z+.054),.184,c,9)
        rod((1.17,y+.072,z+.054),(1.206,y+.075,z+.054),.152,3,9)
    for i in range(6):
        x=(i-2.5)*.231
        rod((x,-.34,.108),(x+.314,.077,.733+(i%3)*.067),.044,1)
    for i in sides:
        pot(i*.37,.003,.566,[(0,.146),(.133,.077)],20,7)


def roots():
    pot(0,.244,0,[(0,.693),(.359,.62),(.517,.488)],16,7)
    pot(0,.244,.517,[(0,.493),(.114,.411)],20,7)
    pot(0,.244,.535,[(0,.341),(.563,.223),(.641,.297)],1,8)
    pot(0,.244,1.176,[(0,.259),(.014,.258)],3,8)
    for i in range(5):
        a=-.24-i*.669
        x,y=cos(a),sin(a)
        rod((.19*x,.244+.19*y,.892),(.571*x,.222+.571*y,.508),.128,2,5)
        rod((.571*x,.222+.571*y,.508),(.871*x,.143+.879*y,.073),.086,1,5)
        pot(.87*x,.143+.87*y,0,[(0,.093),(.127,.059)],1,5)


items = {
    path: ("Split log path","timber boardwalk",(1.27,.42,2),(0,-2.035,0,0)),
    stones: ("Three stones","stream crossing",None,(0,0,0,0)),
    stumps: ("Stump trail","tree rounds",None,(0,2.07,0,0)),
    cascade: ("Mossy cascade","waterfall foam",(1.99,1.21,1.371),(-2.352,1.267,0,0)),
    dam: ("Log dam","driftwood branches",(2.24,.58,.707),(2.193,.426,0,-18)),
    roots: ("Exposed roots","bank erosion",(1.21,.839,1.08),(-1.946,-1.096,0,0)),
}
proxies = {
    "stones":[proxy(.112 if j else -.086,.21,-j*.69,.632,.42,.69) for j in (-1,0,1)],
    "stumps":[proxy(j*.152,.21,-j*.69,.568,.42,.69) for j in (-1,0,1)],
}
route_height=1.335
route=[(0,2.79),(0,-2.886)]
