"""Painted Caravan Dye Camp. Banded vessels and fabric racks."""
from source.collision import box as proxy
from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("211832 342965 4b409b 8084ca 0b485c 127580 37b49b b4d69c 743828 b5572d dc8746 fff3c9 85294a cf4253 f8bc48 ffd58a".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])



title="Painted Caravan Dye Camp"
category="furniture"
theme=["painted","caravan","textiles"]


def indigo():
    paint(0,0,0,[(0,.301),(.264,.453),(.476,.486),(.55,.458),(.621,.47)],[[24,25],[25,26,25],[30,28],[24]],12)
    pot(0,0,.612,[(0,.432),(.014,.432)],18,12)
    rod((.046,.059,.61),(.381,.189,1.262),.033,24,8)
    for j in range(6):
        x=.184*cos(j*1.043)
        y=.184*sin(j*1.043)
        pot(x,y,.621,[(0,.024),(.011,.046)],19,6)


def rail():
    for s in (-1,1):
        x=s*1.362
        box(x,0,.068,.234,.819,.136,24)
        pot(x,0,.125,[(0,.091),(2.426,.071)],25,8)
        pot(x,0,2.449,[(0,.094),(.156,.034)],30,8)
    rod((-1.52,0,2.422),(1.52,0,2.422),.071,24,8)
    for i in range(4):
        x=(i-1.5)*.581
        box(x,0,2.367,.501,.172,.281,[18,29,21,30][i])
        box(x,-.089,2.236,.504,.031,.052,27)


def press():
    box(0,0,.116,1.227,.851,.232,24)
    for s in (-1,1):
        box(s*.523,0,.833,.132,.249,1.246,25)
    for j in range(4):
        box(.017*(j%2),0,.283+j*.097,.796,.766,.101,[17,18,19,27][j])
    box(0,0,.657,.871,.819,.103,25)
    box(0,0,1.41,1.311,.324,.161,24)
    pot(0,0,.681,[(0,.086),(.973,.086)],16,8)
    for j in range(6):
        pot(0,0,.747+j*.092,[(0,.126),(.041,.113)],30,8)
    box(0,0,1.618,.968,.086,.091,28)


def pigment():
    box(0,0,.078,1.292,.788,.156,24)
    for j in range(2):
        for i in range(3):
            x,y=(i-1)*.402,(j-.5)*.364
            paint(x,y,.15,[(0,.12),(.17,.167),(.211,.149)],[[25,26],[30]],8)
            pot(x,y,.356,[(0,.132),(.08,.071)],[18,21,29,23,28,30][i+3*j],6)


def bolt():
    box(0,0,.077,1.107,.801,.154,24)
    for x,y,h,c in [(-.31,.159,1.11,29),(.036,.159,1.283,17),(.362,.159,.933,30),(-.166,-.163,.889,21),(.198,-.163,.656,28)]:
        paint(x,y,.149,[(0,.154),(.213,.154),(.292,.154),(h-.1,.154),(h,.154)],[[c],[27],[c,c,c,30],[c]],8)
        pot(x,y,h+.142,[(0,.076),(.064,.076)],24,6)


def saffron():
    for a in (0,2*pi/3,4*pi/3):
        x,y=.31*cos(a),.31*sin(a)
        pot(x,y,0,[(0,.073),(.301,.06)],16,6)
    paint(0,0,.212,[(0,.259),(.201,.443),(.249,.482),(.391,.459)],[[24,25],[30],[28,29,28]],10)
    pot(0,0,.602,[(0,.407),(.019,.407)],30,10)
    for j in range(5):
        x=(j-2)*.113
        rod((x,-.118,.62),(x,-.246,.732),.046,29,6)
        rod((x,-.246,.732),(x,.261,1.148),.046,31,6)


items={
    rail:("High drying rail","fabric swatch",None,(0,1.981,0,0)),
    indigo:("Indigo vat","dye paddle",(.963,.637,.963),(-3.043,1.981,0,0)),
    press:("Cloth screw press","folded linen",(1.241,1.505,.846),(3.043,1.981,0,0)),
    pigment:("Pigment tray","powder bowls",(1.292,.411,.788),(-3.043,-1.981,0,0)),
    bolt:("Bolt cradle","cloth rolls",(1.107,1.267,.801),(0,-1.981,0,0)),
    saffron:("Saffron bath","yarn kettle",(.924,.631,.924),(3.043,-1.981,0,0)),
}
proxies={
    "rail":[proxy(s*1.362,1.293,0,.234,2.586,.23) for s in (-1,1)]+[proxy(0,2.382,0,2.49,.354,.21)],
}
route=[(-4.371,0),(4.371,0)]
