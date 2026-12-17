"""Pinehalter. A sliding stall bay under a snow hood."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
category="structure"
theme=["medieval","winter"]
title="Pinehalter   /   Winter stable"
palette.extend("2b2635 423341 603b31 86503b b07749 d7a364 f2ce81 254e59 427478 73a2a0 a9483a 757b92 b9c8dd e7f3f5".split())
sides=(-1,1)


def stall():
    for x in (-1.99,-.814,.814,1.99):
        box(x,0,1.269,.171,.209,2.538,18)
        box(x,0,.17,.214,.274,.34,27)
    for s in sides:
        for j in range(6):
            x=(.971+.172*j)*s
            box(x,0,.599,.17,.128,1.198,19+j%2)
            box(x,0,1.804,.044,.045,1.189,16)
        box(1.411*s,0,1.221,1.168,.188,.119,18)
    box(0,0,2.444,4.176,.294,.223,17)
    box(0,-.182,2.45,4.097,.097,.092,27)
    for x in (-1.19,-1.936):
        box(x,-.218,2.216,.091,.112,.548,16)
    for j in range(7):
        x=-2.207+.209*j
        box(x,-.218,1.08,.206,.122,1.938,24)
    for z in (.198,1.979):
        box(-1.58,-.286,z,1.487,.09,.141,23)
    box(-1.006,-.311,1.103,.081,.085,.317,16)


def hood():
    def rib(x):
        return [(x,y,z) for y,z in [(-.844,0),(.192,.376),(.192,.497),(-.844,.121)]]
    loft([rib(-2.224),rib(2.224)],18)
    for j in range(11):
        x=(j-5)*.394
        loft([[(u,v,w+.114) for u,v,w in rib(x+t)] for t in (-.196,.196)],29)
        box(x,-.836,.159,.388,.086,.088+.054*(j%3),28)
    for s in sides:
        box(2.187*s,0,.313,.071,.403,.172,19)


def blankets():
    for s in sides:
        box(.682*s,0,.743,.107,.112,1.486,18)
        box(.682*s,0,.074,.177,.758,.148,27)
    box(0,0,1.372,1.533,.158,.117,19)
    for j,c in enumerate((26,24,20)):
        x=(j-1)*.414
        box(x,0,1.459,.383,.256,.068,c)
        for s in sides:
            box(x,.122*s,.944,.383,.054,1.058,c)
        for z in (.501,.582,1.288):
            box(x,-.153,z,.381,.016,.041,22)


def hooks():
    box(0,0,.163,1.404,.429,.326,18)
    for s in sides:
        box(.532*s,0,.854,.097,.156,1.708,19)
    box(0,0,1.562,1.433,.186,.278,20)
    for j in range(3):
        x=(j-1)*.452
        rod((x,-.081,1.587),(x,-.308,1.587),.044,27,8)
        for k in range(12):
            def p(a):
                return (x+.161*cos(a),-.244,1.111+.479*sin(a))
            rod(p(pi*k/6),p(pi*(k+1)/6),.032,17+j,6)
        box(x,-.25,.631,.116,.086,.132,21)


def chute():
    box(0,0,.662,.871,.722,1.324,23)
    box(0,-.385,.492,.716,.116,.435,17)
    box(0,-.537,.367,.779,.637,.153,19)
    for s in sides:
        box(.371*s,-.569,.563,.084,.561,.349,20)
    box(0,-.809,.489,.717,.091,.238,18)
    box(0,-.557,.54,.654,.409,.056,22)
    box(0,0,1.384,.963,.801,.127,24)
    box(0,0,1.486,.251,.104,.094,16)


def cart():
    for s in sides:
        z=.313*cos(pi/12)
        rod((0,.407*s,z),(0,.526*s,z),.313,18,12)
        rod((0,.509*s,z),(0,.542*s,z),.172,27,10)
        box(.455,.307*s,.237,.071,.071,.474,18)
        rod((.302,.32*s,.489),(1.165,.337*s,.885),.043,20,6)
    box(0,0,.491,1.392,.804,.119,19)
    for x in (-.521,0,.521):
        for s in sides:
            box(x,.382*s,.846,.091,.078,.866,18)
    for j in range(3):
        z=.656+j*.238
        box(0,0,z,1.222,.681,.222,21+j%2)
        for t in sides:
            box(.269*t,0,z,.066,.698,.231,19)


items={
    stall:("Stall front","sliding wood",None,(0,.639,0,0)),
    hood:("Snow hood","sloping canopy",None,(0,.639,2.485,0)),
    blankets:("Blanket stand","horse blankets",(1.429,1.426,.351),(-3.457,.019,0,22)),
    hooks:("Harness hooks","leather straps",(1.366,1.681,.389),(3.091,.334,0,-12)),
    chute:("Feed chute","oat hopper",(.861,1.43,.878),(-1.876,-.701,0,0)),
    cart:("Straw cart","stable bales",(1.348,1.138,.977),(1.751,-1.184,0,-4)),
}
proxies={"stall":[proxy(-1.517,1.157,.068,1.615,2.314,.437),proxy(1.397,1.157,0,1.38,2.314,.304),proxy(0,2.444,0,4.176,.223,.337)],
         "hood":[proxy(0,.315,.304,4.44,.497,1.011)]}
route=[(0,2.292),(0,-1.579)]
