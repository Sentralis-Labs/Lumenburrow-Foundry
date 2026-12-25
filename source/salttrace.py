"""Salttrace. Salt transport."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Salttrace   /   Salt road"
palette.extend("432f30 714837 986141 b88153 d7a46a f9d99a fff3d0 f5ffff a9d4ce 65baba 398c94 25546a".split())


def wagon():
    box(0,0,.746,1.499,2.473,.181,17)
    for s in (-1,1):
        rod((-.989,s*.823,.51),(.989,s*.823,.51),.094,16,8)
        box(0,s*.823,.613,1.366,.204,.182,17)
        box(s*.693,0,1.056,.099,2.418,.529,19)
        box(0,s*1.169,.997,1.368,.091,.391,20)
        for t in (-1,1):
            x,y=s*.903,t*.823
            rod((x-.147,y,.51),(x+.147,y,.51),.138,27,8)
            for j in range(12):
                a,b=j*pi/6,(j+1)*pi/6
                loft([[(X,y+r*cos(k),.51+r*sin(k)) for r,k in [(.41,a),(.51,a),(.51,b),(.41,b)]] for X in [x-.069,x+.069]],17)
                if j%2==0:
                    rod((x,y,.51),(x,y+.44*cos(a),.51+.44*sin(a)),.051,20,6)
    for j in range(12):
        a,b=j*pi/12,(j+1)*pi/12
        loft([[(r*cos(k),y,1.308+r*1.49*sin(k)) for r,k in [(.668,a),(.762,a),(.762,b),(.668,b)]] for y in [1.244,-1.244]],21 if j%3 else 25)
    box(0,1.149,1.57,1.174,.071,.692,21)


def sacks():
    for i in range(3):
        box(0,.247*(i-1),.064,1.273,.235,.128,19)
    for i in range(3):
        x=.393*(i-1)
        pot(x,0,.127,[(0,.162),(.079,.196),(.414,.214),(.548,.123),(.602,.064),(.689,.114)],21+i,9)
        pot(x,0,.695,[(0,.098),(.041,.082)],17,8)
        box(x,-.201,.433,.194,.049,.146,26)
        for j in range(i+1):
            box(x-.05+.05*j,-.228,.433,.021,.014,.091,23)


def marker():
    pot(0,0,0,[(0,.548),(.136,.516),(.298,.372),(1.332,.314),(1.566,.115)],27,6)
    for j in range(3):
        box(0,-.289,.638+j*.182,.369-.059*j,.063,.067,23)
    pot(0,0,1.281,[(0,.332),(.091,.309)],20,6)


def yoke():
    box(0,0,.116,1.692,.24,.232,18)
    for s in (-1,1):
        rod((s*.773,0,.168),(s*.143,1.493,.534),.087,19,6)
        box(s*.574,-.118,.191,.081,.267,.232,27)
    rod((0,0,.197),(0,1.556,.542),.065,17)
    box(0,1.5,.533,.461,.236,.143,27)
    pot(0,1.52,.604,[(0,.063),(.097,.049)],21,6)


def bag():
    pot(0,0,0,[(0,.187),(.116,.243),(.509,.286),(.56,.285),(.56,.246),(.398,.225)],18,10)
    pot(0,0,.394,[(0,.228),(.059,.174)],21,10)
    for j in range(12):
        a,b=j*pi/12,(j+1)*pi/12
        rod((.266*cos(a),0,.544+.463*sin(a)),(.266*cos(b),0,.544+.463*sin(b)),.028,16,6)
    for i in range(7):
        a=i*2*pi/7
        rod((.15*cos(a),.15*sin(a),.412),(.211*cos(a),.211*sin(a),.649+.034*(i%3)),.031,14,5)


def sling():
    for j in range(5):
        box(0,.172*(j-2),.062,1.154,.165,.124,19)
    for s in (-1,1):
        for t in (-1,1):
            rod((s*.513,t*.363,.058),(s*.091,0,1.393),.036,21,6)
    for j in range(8):
        a,b=j*pi/4,(j+1)*pi/4
        rod((.124*cos(a),0,1.467+.124*sin(a)),(.124*cos(b),0,1.467+.124*sin(b)),.039,27,6)
    for j in range(3):
        box(0,0,.212+j*.172,.821-.067*j,.621-.062*j,.17,22+j%2)


items={
    wagon:("Salt road wagon","canvas carrier",(2.063,2.322,2.494),(0,.413,0,0)),
    sacks:("Graded salt","weighed sacks",(1.211,.768,.647),(-2.565,1.434,0,0)),
    marker:("Salt road stone","boundary marker",(.662,1.422,.618),(2.303,1.458,0,0)),
    yoke:("Tow frame","wagon hitch",None,(0,-2.324,0,0)),
    bag:("Feed nosebag","oats strap",(.473,.487,.46),(-2.191,-.235,0,0)),
    sling:("Salt lift","sling blocks",(1.062,.664,.774),(2.319,-.658,0,0)),
}
proxies={"yoke":[proxy(0,.216,0,1.691,.432,.264),proxy(0,.306,-.826,.897,.612,1.375)]}
route=[(-1.457,2.53),(-1.429,-2.434)]
