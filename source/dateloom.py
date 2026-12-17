"""Dateloom. Oasis harvest."""
title="Dateloom   /   Palm gardens"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
theme=["desert","rural"]
category="structure"
palette.extend("402333 66312a 974737 b9653b cf8851 e8a963 f4cd85 294a3e 4a693c 6d903e a1b555 1a5d71 21888f 5cbfb1 9e3d47".split())


def date(x,y,z,r,c):
    pot(x,y,z,[(0,r*.54),(.914*r,r),(2.203*r,r*.667)],c,5)

categories={"palm":"vegetation","offshoot":"vegetation"}


def frond(x,y,z,a,r,c,rise):
    loft([[(x+r*(d*cos(a)-i*w*sin(a)),y+r*(d*sin(a)+i*w*cos(a)),z+r*(h+v*t))
           for i,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for d,w,h,t in [(0,.083,0,.029),(.576,.19,.226+rise*.42,.046),(1.039,.014,rise-.157,.015)]],c)


def palm():
    pot(0,0,0,[(0,.429),(.41,.293),(3.819,.199),(4.219,.341)],18,7)
    for j in range(8):
        frond(0,0,4.17,j*pi/4,1.992-.236*(j%2),23+j%4,.432*(j%2))
    for j in range(3):
        a=j*pi*.667
        x,y=.343*cos(a),.343*sin(a)
        pot(x,y,3.465,[(0,.071),(.422,.229),(.72,.092)],19+j,5)


def offshoot():
    for j in range(2):
        x=j*.652-.326
        pot(x,0,0,[(0,.231),(.539-j*.26,.143)],19,6)
        for i in range(6):
            frond(x,0,.464-j*.235,i*pi/3+j*.413,1.096-j*.323,24+(i+j)%3,.541+i%2*.362)


def truss():
    pot(0,0,.127,[(0,.156),(.657,.104),(1.094,.044)],19,6)
    for i in range(5):
        for j in range(7):
            a=j*2*pi/7+i*.36
            r=.127+.032*min(i,4-i)
            date(r*cos(a),r*sin(a),i*.149,.091,17+(i+j)%3)
    for z in [.541,.657]:pot(0,0,z,[(0,.286),(.074,.261)],22,9)


def hook():
    pot(0,0,0,[(0,.049),(2.276,.041)],20,8)
    pot(0,0,2.198,[(0,.068),(.184,.062)],17,8)
    for j in range(7):
        def p(k):
            return .244*(cos(k*.531)+1),0,2.334+.244*sin(k*.531)
        rod(p(j),p(j+1),.038,6,5)


def hammock():
    for s in [-1,1]:
        x=s*1.359
        box(x,0,.069,.191,1.151,.138,17)
        box(x,0,.726,.132,.126,1.429,18)
        rod((x,-.456,.094),(x,0,.87),.058,19)
        rod((x,.456,.094),(x,0,.87),.058,19)
        rod((x,-.529,1.286),(x,.529,1.286),.056,21,8)
    def p(i,y):
        x=i*1.359/6
        return x,y,.413+.873*(x/1.359)**2
    for j in range(7):
        y=(j-3)*.13
        for i in range(-6,6):
            rod(p(i,y),p(i+1,y),.096,27 if j%3 else 22)
    for j in range(9):
        date(.253*cos(j*2.37),.338*sin(j*2.37),.471,.078,17+j%3)


def tray():
    box(0,0,.037,1.017,.681,.074,20)
    for s in [-1,1]:
        box(s*.488,0,.109,.048,.681,.136,18)
        box(0,s*.321,.109,.936,.046,.136,18)
    for i in range(5):
        for j in range(3):
            x,y=(i-2)*.178,(j-1)*.181
            pot(x,y,.069,[(0,.083),(.099,.086),(.117,.071)],17+(i+j)%2,8)
            box(x,y,.187,.071,.019,.009,21)


items={
    palm:("Date palm","laden crown",(.511,3.898,.514),(-3.914,2.726,0,0)),
    hammock:("Fruit hammock","woven catch",(2.749,.609,.923),(0,2.726,0,0)),
    offshoot:("Palm shoots","new crowns",None,(3.914,2.726,0,0)),
    hook:("Palm hook","curved blade",None,(-3.914,-1.979,0,0)),
    tray:("Date cakes","pressed fruit",None,(0,-1.979,0,0)),
    truss:("Fruit truss","bound dates",None,(3.914,-1.979,0,0)),
}
route=[(-6,0),(6,0)]
