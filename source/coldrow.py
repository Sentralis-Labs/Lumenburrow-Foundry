"""Coldrow. Winter vegetable crowns on earth beds."""
title="Coldrow   /   Frost garden"
from source.mesh import box,pot,rod,loft,palette
from math import pi,cos,sin
palette.extend("352635 50352f 694635 87533a 325440 48714d 75a351 a8bf5a d1d98b f3e2b8 a53257 6b2a45 70854f".split())
category="vegetation"
theme=["rural","winter"]


def leaf(x,y,z,a,r,h,w,c):
    def p(u,v,t):
        return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z+t)
    loft([[p(u,v,t) for u,v in [(.01,-.017),(.055,-.015),(.055,.015),(.01,.017)]] if not t else
          [p(u,v,t) for u,v in [(r-.038,-w),(r+.033,-w*.8),(r+.033,w*.8),(r-.038,w)]] for t in [0,h]],c)


def cabbage():
    pot(0,0,0,[(0,.448),(.098,.353)],18,8)
    pot(0,0,.072,[(0,.144),(.19,.232),(.326,.111)],23,7)
    for j in range(10):
        a=j*pi/5
        leaf(0,0,.061,a,.295-.05*(j%2),.173+.119*(j%2),.134,20+j%3)


def sprouts():
    pot(0,0,0,[(0,.286),(.079,.232)],18,6)
    pot(0,0,.069,[(0,.053),(.756,.029)],22,5)
    for j in range(10):
        a=j*2.4
        pot(.074*cos(a),.074*sin(a),.106+.055*j,[(0,.038),(.041,.058),(.082,.028)],21+j%3,4)
    for j in range(5):
        leaf(0,0,.64,j*pi*.4,.233,.227,.095,21+j%2)


def leek():
    box(0,0,.052,.792,.431,.104,18)
    for j in range(3):
        x=(j-1)*.242
        pot(x,0,.08,[(0,.053),(.314,.041)],25,5)
        for i in range(6):
            leaf(x,0,.284,i*pi/3,.173,.284+.072*(i%3),.021,20+i%3)


def beet():
    box(0,0,.049,.857,.506,.098,17)
    for s in [-1,1]:
        x=s*.216
        pot(x,0,.039,[(0,.041),(.108,.136),(.175,.083)],27,6)
        for i in range(4):
            a=i*pi/2+s*.256
            rod((x,0,.16),(x+.103*cos(a),.103*sin(a),.386),.018,26)
            leaf(x+.088*cos(a),.088*sin(a),.342,a,.143,.126+.134*(i%2),.081,20+i%2)


def radish():
    pot(0,0,0,[(0,.423),(.128,.381)],19,7)
    for j in range(3):
        x=.206*cos(j*pi*2/3)
        y=.206*sin(j*pi*2/3)
        pot(x,y,.082,[(0,.067),(.092,.121),(.151,.073)],26,6)
        for i in range(4):
            leaf(x,y,.208,i*pi/2,.11,.155+.096*(i%2),.056,22+i%3)


def turnip():
    pot(0,0,0,[(0,.361),(.128,.306)],18,8)
    pot(0,0,.064,[(0,.122),(.142,.224),(.197,.178)],25,8)
    pot(0,0,.255,[(0,.191),(.113,.08)],27,8)
    for j in range(9):
        leaf(0,0,.322,j*pi*2/9,.108+.081*(j%3),.321-.097*(j%3),.067,21+j%3)


items={
    cabbage:("Savoy rosette","folded leaves",None,(-1.49,.849,0,0)),
    sprouts:("Sprout stalk","brassica buds",None,(0,.849,0,0)),
    leek:("Leek row","pale stems",None,(1.486,.849,0,0)),
    beet:("Beet twins","red petioles",None,(-1.49,-.81,0,0)),
    radish:("Radish cluster","winter roots",None,(0,-.81,0,0)),
    turnip:("Purple crown","turnip greens",None,(1.486,-.81,0,0)),
}
route=[(-2,0),(2,0)]
