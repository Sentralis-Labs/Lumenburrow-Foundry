"""Cozy Alpaca Herd. Upland animals with low and high neck poses."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("322439 543439 85513e aa6640 ce8c54 ebb678 fbdca7 fff3de 285557 388b7a 76b44d bbd462 cb4254 ee7964 ffac88 939598".split())
theme=["cozy","alpaca","farm"]

title="Cozy Alpaca Herd"
category="animal"


def fluff(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.543*r),(.62*h,.989*r),(1.318*h,r),(2*h,.613*r)],c,n)


def head(y,z,r,c,tilt=.1):
    fluff(0,y,z,r,.94*r,c,9)
    fluff(0,y-.78*r,z-.223*r,r*.647,.483*r,22,8)
    fluff(0,y-1.318*r,z-.17*r,.226*r,.145*r,17,6)
    for s in (-1,1):
        rod((.457*r*s,y,z+.561*r),((.682+tilt*s)*r*s,y+.158*r,z+1.611*r),.169*r,c,6)
        rod((.491*r*s,y-.122*r,z+.836*r),((.671+tilt*s)*r*s,y-.006*r,z+1.491*r),.068*r,29,5)
        fluff(s*.573*r,y-.714*r,z+.156*r,.122*r,.163*r,16,6)
        fluff(s*.612*r,y-.816*r,z+.198*r,.044*r,.063*r,23,4)
        fluff(s*.271*r,y-.457*r,z+.724*r,.387*r,.341*r,c,6)


def torso(h,c,k=1,stride=0):
    for s in (-1,1):
        for j in (-1,1):
            x,y=s*.166*k,j*.248*k
            step=s*j*stride
            pot(x,y+step,0,[(0,.068*k),(.11*k,.083*k)],17,6)
            rod((x,y+step,.082*k),(x,y,h),.066*k,c,6)
            fluff(x,y,h-.168*k,.103*k,.193*k,c,5)
    loft([[(r*k*cos(j*pi/5),1.576*r*k*sin(j*pi/5),h+z*k) for j in range(10)] for z,r in [(-.315,.149),(-.159,.298),(.139,.329),(.334,.216)]],c)
    fluff(0,.491*k,h+.094*k,.106*k,.159*k,c,6)


def lookout():
    torso(.814,23)
    rod((0,-.237,.841),(0,-.334,1.523),.174,23,9)
    head(-.341,1.621,.211,23)
    pot(0,-.282,1.106,[(0,.197),(.133,.199)],25,9)
    fluff(0,-.494,1.113,.068,.071,21,5)


def graze():
    torso(.733,20)
    rod((0,-.257,.737),(0,-.693,.326),.164,20,8)
    head(-.802,.251,.203,20,-.139)
    for j in (-1,1):
        rod((0,-1.057,.198),(.237*j,-1.089,.123),.026,26,5)


def cria():
    torso(.526,22,.609)
    rod((0,-.137,.52),(0,-.237,.793),.111,22,8)
    head(-.248,.907,.167,22,.155)
    for s in (-1,1):
        fluff(s*.149,-.099,.523,.072,.119,23,6)


def lounge():
    for s in (-1,1):
        fluff(s*.194,-.243,.091,.103,.091,21,6)
        fluff(s*.18,.232,.101,.14,.101,21,7)
        fluff(0,.169*s,.319+.014*s,.362,.289,21,8)
    rod((0,-.261,.346),(0,-.334,.876),.179,21,8)
    head(-.369,.971,.211,21,.161)
    fluff(0,.492,.377,.142,.123,21,6)


def trek():
    torso(.772,19,1,.086)
    rod((0,-.291,.798),(0,-.487,1.382),.162,19,8)
    head(-.532,1.481,.213,19)
    box(0,.052,1.104,.694,.487,.122,28)
    for s in (-1,1):
        box(s*.353,.052,.861,.221,.419,.399,24)
        box(s*.361,.052,1.012,.244,.442,.093,25)
        box(s*.47,.052,.921,.039,.123,.134,21)


def walk():
    torso(.716,23,1,.132)
    rod((0,-.23,.694),(0,-.618,1.143),.179,23,8)
    head(-.666,1.279,.221,18,-.127)
    for j in (-1,1):
        fluff(j*.23,.096,.805,.132,.164,18,6)


items={
    lookout:("Bell lookout","upright collar",(.578,1.693,.918),(-2.214,2.087,0,0)),
    graze:("Grazing alpaca","grass feeding",(.574,.942,1.161),(0,2.087,0,0)),
    cria:("Alpaca cria","young calf",(.371,1.026,.621),(2.214,2.087,0,0)),
    lounge:("Resting alpaca","folded legs",(.637,1.061,.982),(-2.214,-2.116,0,0)),
    trek:("Trail packer","panniers load",(.882,1.529,1.138),(0,-2.116,0,0)),
    walk:("Piebald walker","stride patches",(.642,1.347,1.193),(2.214,-2.116,0,0)),
}
route=[(-3.341,0),(3.342,0)]
