"""Mini Golf Course Obstacles. Static fairground landmarks."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("202337 324364 586886 83a4ae c68c58 eec689 ffe9b5 fffbed 145453 217960 38a868 84c762 b43241 ed503d ff9e24 ffd84c".split())
theme=["classic","sports","golf"]


title="Mini Golf Course Obstacles"
category="structure"


def windmill():
    for x in (-.394,.394):
        box(x,0,.27,.304,.719,.54,22)
    pot(0,0,.49,[(0,.637),(.892,.392)],22,10)
    pot(0,0,1.367,[(0,.514),(.524,.069)],28,10)
    rod((0,-.463,1.032),(0,-.776,1.032),.091,20,9)
    for i in range(4):
        a=i*pi/2+.816
        def blade(r):
            return r*cos(a),-.699,1.032+r*sin(a)
        rod(blade(0),blade(.896),.049,17,7)
        rod(blade(.352),blade(.919),.114,29,5)


def loop():
    for s in (-1,1):
        box(s*.289,0,.074,.173,1.816,.148,17)
    for i in range(24):
        a=i*pi/12
        def rim(t):
            return .491*(t/pi-1),.783*sin(t),.091+.783*(1-cos(t))
        x,y,z=rim(a)
        u,v,w=rim(a+pi/12)
        for j in range(-1,2):
            rod((x+j*.16,y,z),(u+j*.16,v,w),.089,31 if abs(j)==1 else 29,5)


def castle():
    for x in (-.511,.511):
        pot(x,0,0,[(0,.314),(.122,.319),(.171,.278),(.941,.278),(1.041,.339)],18,10)
        pot(x,0,1.031,[(0,.347),(.54,.032)],29,10)
        box(x,-.27,.676,.093,.044,.289,16)
    box(0,0,.662,.819,.363,.421,19)
    for x in (-.169,.169): box(x,0,.932,.147,.37,.122,18)


def rotor():
    pot(-.518,0,0,[(0,.254),(.104,.246),(.131,.103),(.791,.103)],17,9)
    for i in range(3):
        a=i*2*pi/3
        x,y=.779*cos(a),.779*sin(a)
        rod((-.518,0,.575),(x-.518,y,.575),.061,30,7)
        rod((x-.518,y,.575),(x-.518,y,.058),.091,29,8)
    pot(-.518,0,.628,[(0,.128),(.165,.113)],31,10)


def tunnel():
    for x in (-.517,.517):
        box(x,0,.036,.212,1.581,.072,17)
    for i in range(13):
        a=i*pi/12
        x=.517*cos(a)
        z=(.091 if i in (0,12) else .101+.517*sin(a))
        rod((x,-.771,z),(x,.771,z),.091 if i in (0,12) else .104,24+i%3,8)


def gate():
    for x in (-.634,.634):
        box(x,0,.546,.181,.34,1.092,17)
        box(x,0,.084,.371,.496,.168,18)
    box(0,0,1.048,1.537,.331,.247,29)
    for i in range(-3,4):
        h=.167+.129*abs(i)
        box(i*.143,0,.932-h/2,.085,.106,h,31)
        box(i*.143,-.171,1.041,.079,.021,.11,23)


items={
    windmill:("Sail windmill","cross rotor",(1.092,1.493,.99),(-3.423,2.021,0,0)),
    loop:("Loop track","spiral rail",(1.175,1.533,1.729),(.077,2.182,0,0)),
    castle:("Twin turret castle","round towers",(1.58,1.096,.596),(3.593,2.026,0,0)),
    rotor:("Spinner stand","three paddles",(1.56,.651,1.456),(-3.555,-2.116,0,0)),
    tunnel:("Ribbed tunnel","arched cover",(1.205,.612,1.521),(.073,-2.103,0,0)),
    gate:("Hanging gate","brass teeth",(1.448,1.14,.351),(3.53,-2.162,0,0)),
}
route=[(-5.107,0),(5.155,0)]
