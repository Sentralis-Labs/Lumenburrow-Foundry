"""Gillsong. Homes beneath the mushroom caps."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Gillsong   /   Fungus hamlet"
palette.extend("2c253f 524257 81445a b34245 e26647 f7a356 f7d99b ffecc7 23565e 377976 73c390 bfc951".split())


def stem():
    pot(0,0,0,[(0,2.061),(.657,2.175),(1.009,2.107)],17,12)
    box(0,-1.949,.504,1.987,.902,1.008,18)
    for j in range(-1,9):
        a,b=j*pi/6,(j-1)*pi/6
        loft([[(r*cos(u),r*sin(u),z+1.008) for r,u in [(w-.214,b),(w,b),(w,a),(w-.214,a)]]
              for z,w in [(0,1.628),(.448,1.524),(1.752,1.329),(2.284,1.588),(2.646,1.792)]],22+j%2)
        rod((1.603*cos(a),1.603*sin(a),1.145),(1.334*cos(a),1.334*sin(a),2.777),.081,21,6)
    for s in [-1,1]:
        box(.735*s,-1.277,2.064,.16,.273,2.112,17)
        rod((1.222*s,-.904,2.44),(.944*s,-.685,2.44),.363,24,12)
        rod((1.237*s,-.919,2.44),(1.194*s,-.894,2.44),.261,21,12)
    box(0,-1.292,3.318,1.886,.426,.451,17)


def cap():
    pot(0,0,0,[(0,1.842),(.199,2.252),(.419,2.383),(.784,2.022),(1.483,1.242),(1.733,.674),(1.839,.197)],19,16)
    for i in range(14):
        a=i*pi/7
        r=1.534+.497*(i%2)
        h=1.167-.468*(i%2)
        rod((r*cos(a),r*sin(a),h),((r+.09)*cos(a),(r+.09)*sin(a),h+.1),.23 if i%2 else .326,23,8)
    for j in range(18):
        a=j*pi/9
        rod((1.613*cos(a),1.613*sin(a),.088),(2.233*cos(a),2.233*sin(a),.266),.084,21,5)


def porch():
    for s in [-1,1]:
        pot(s*.826,-.344,0,[(0,.139),(.181,.112),(1.926,.063),(2.194,.129)],17,8)
    for j in range(-4,5):
        x=j*.222
        h=2.306-.129*(x*x)
        rod((0,.426,2.287),(x,-.602,h-.043),.091,21,6)
        box(x,-.172,h+.073,.221,1.138,.149,25)
    box(0,.284,2.45,2.018,.33,.137,24)


def stairs():
    for j in range(7):
        a,b=j*.121,(j+1)*.121
        h=.144*(j+1)
        loft([[(-3.49+r*cos(t),r*sin(t),z) for r,t in [(2.822,a),(4.158,a),(4.158,b),(2.822,b)]] for z in [0,h]],21+j%2)
        x,y=-3.49+4.081*cos(a+.06),4.081*sin(a+.06)
        if j:
            rod((last[0],last[1],h+.57),(x,y,h+.714),.049,26,6)
        last=(x,y)
        pot(x,y,h-.027,[(0,.059),(.719,.044),(.784,.076)],24,6)


def balcony():
    for j in range(9):
        a,b=(j-4.5)*.166,(j-3.5)*.166
        loft([[(r*cos(t)-1.56,r*sin(t),z) for r,t in [(1.45,a),(2.413,a),(2.413,b),(1.45,b)]] for z in [0,.143]],17+j%2)
        def p(t,z):
            return (2.349*cos(t)-1.56,2.349*sin(t),z)
        rod(p(a,.111),p(a,.973),.04,25,6)
        rod(p(a,.934),p(b,.934),.058,26,6)
    rod(p(b,.111),p(b,.973),.04,25,6)


def gutter():
    for s in [-1,1]:
        box(s*.169,0,.174,.078,2,.348,24)
    box(0,0,.087,.301,2,.174,25)
    for j in range(5):
        box(0,(j-2)*.36,.206,.412,.091,.404,17)


items={
    stem:("Fluted stem","dwelling entrance",None,(0,0,0,0)),
    cap:("Bell cap","spotted roof",None,(0,0,3.65,0)),
    porch:("Gill porch","entry awning",None,(0,-1.809,1.008,0)),
    stairs:("Curved stair","wedge steps",None,(-3.49*(1-cos(.847)),-2.4-3.49*sin(.847),0,-.847*180/pi)),
    balcony:("Spore balcony","outer gallery",None,(1.563,0,1.531,0)),
    gutter:("Rain channel","gutter drain",None,(-1.744,0,1.008,0)),
}
proxies={
    "stem":[proxy(0,.504,0,3.911,1.008,3.842),proxy(0,.504,2.16,1.987,1.008,.48),proxy(0,2.257,-1.238,2.08,2.498,.292),proxy(0,3.419,1.29,1.849,.588,.391)]+[proxy(s*1.323,2.314,0,.289,2.612,1.862) for s in [-1,1]]+[proxy(s*.941,2.073,1.137,.584,2.13,.339) for s in [-1,1]],
    "porch":[proxy(s*.826,1.043,.344,.178,2.086,.167) for s in [-1,1]]+[proxy(0,2.308,.151,1.99,.286,1.151)],
    "stairs":[proxy(3.49*(cos((j+.5)*.121)-1),.072*(j+1),-3.49*sin((j+.5)*.121),1.252,.144*(j+1),.44) for j in range(7)]
}
route_height=1.932
route=[(0,2.319),(0,-.681)]
