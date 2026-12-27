from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("121c35 233551 2c5573 46869a 65bbc1 a7d7d3 e0eee0 fff6d7 a04a29 e39030 fec350 f68c5e 385244 60935b b4d159 83604b".split())
category="structure"
theme=["stylized","heron","marsh"]


title="Stylized Reed Beds and Heron Nests"


def oval(x,y,z,w,d,h,c):
    loft([[(x+w*r*cos(i*tau/8),y+d*r*sin(i*tau/8),z+h*t) for i in range(8)]
          for t,r in ((-1,.23),(-.18,1),(.52,.866),(1,.23))],c)


def pool():
    pot(0,0,0,[(0,.801),(.121,.919),(.211,.872)],18,10)
    pot(0,0,.202,[(0,.871),(.047,.845)],20,10)


def reeds(x,y,h):
    for i in (-1,0,1):
        a=x+i*.187
        z=.296+h*(1-.152*abs(i))
        rod((x+i*.083,y,.146),(a,y,z),.038,29,5)
        pot(a,y,z-.122,[(0,.063),(.262,.063),(.311,.041)],31,7)
        rod((x,y,.168),(a+.094,y-.101,z*.732),.067,30,4)


def nest(x,y,z):
    pot(x,y,z,[(0,.261),(.153,.472),(.212,.464)],31,9)
    pot(x,y,z+.194,[(0,.369),(.031,.373)],24,9)
    for i in range(9):
        a=i*tau/9
        def q(t):
            return (x+.424*cos(a+t),y+.427*sin(a+t),z+.241+t*.054)
        rod(q(-.481),q(.484),.043,25 if i%3 else 31,5)


def clump():
    pool()
    for x in (-.491,.018,.457):
        reeds(x,.224,1.462-.314*x)
    oval(.083,-.358,.263,.444,.322,.103,29)


def eggs():
    pool()
    nest(0,0,.218)
    for i in range(3):
        a=tau*i/3
        oval(.144*cos(a),.149*sin(a),.534,.101,.109,.149,21)
    reeds(-.253,.467,.718)


def stump():
    pool()
    pot(0,0,.158,[(0,.371),(.837,.194),(.954,.211)],31,7)
    rod((0,0,.614),(.571,.012,1.367),.113,31,6)
    nest(0,0,1.075)
    reeds(-.477,-.269,.506)


def snag():
    pool()
    rod((-.282,0,.146),(.083,0,1.155),.177,31,6)
    rod((-.781,0,1.017),(.891,0,1.263),.103,31,7)
    for x in (-.458,.426):
        rod((x,0,1.119+.111*x),(x+.061,.13,1.554),.067,31,5)
    reeds(.366,-.312,.469)


def island():
    pool()
    for x,y,z in ((-.393,.057,.374),(.314,.112,.452),(.066,-.415,.302)):
        oval(x,y,z,.392,.309,.226,17)
        oval(x,y,z+.118,.368,.281,.152,28)
    reeds(0,.492,.998)


def blind():
    pool()
    for x in (-.537,0,.537):
        reeds(x,.11,1.238)
    for z in (.644,1.072):
        rod((-.806,.088,z),(.816,.088,z),.063,31)
    nest(0,-.291,.224)


def raft():
    pool()
    for i in range(6):
        y=(i-2.5)*.161
        rod((-.746,y,.304),(.745,y,.304),.094,31,6)
    for x in (-.557,.557):
        rod((x,-.465,.395),(x,.456,.395),.049,29)
    nest(0,0,.361)


def pads():
    pool()
    for i in range(6):
        a=tau*i/6
        x,y=.538*cos(a),.526*sin(a)
        pot(x,y,.238,[(0,.228),(.039,.254)],28+i%3,8)
        if i%2:
            for j in range(4):
                t=j*tau/4
                rod((x,y,.259),(x+.097*cos(t),y+.097*sin(t),.411),.069,22,5)


items={
    clump:("Tall nursery reeds","shelter",(1.483,1.226,1.472),(-4.5,1.8,0,0)),
    blind:("Woven reed nest wall","roost",(1.571,1.158,1.442),(-1.5,1.8,0,0)),
    snag:("Forked drying perch","branch",(1.246,1.142,1.333),(1.5,1.8,0,0)),
    stump:("Raised stump nest","platform",(1.246,1.263,1.351),(4.5,1.8,0,0)),
    eggs:("Heron clutch","eggs",(1.457,.784,1.458),(-4.5,-1.8,0,0)),
    island:("Mossy wading stones","feeding",(1.53,.673,1.392),(-1.5,-1.8,0,0)),
    raft:("Floating stick nest","raft",(1.559,.582,1.418),(1.5,-1.8,0,0)),
    pads:("Feeding pool lilies","pads",(1.514,.296,1.422),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
