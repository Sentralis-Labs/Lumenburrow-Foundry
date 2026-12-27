"""Painted Solar Roofs and Smoke Caps. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("352535 663431 914737 b55f41 d08a57 e4b070 f6d59a fff4db 17325c 275590 3474be 6d9ddb 952737 c43734 ed9f22 ffd463".split())
theme = ["painted","village","sun"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Painted Solar Roofs and Smoke Caps"


def band(z,y,n,w):
    box(0,y,z,w,.047,.154,24)
    for i in range(n):
        x=(i-(n-1)/2)*w/n
        rod((x,y-.019,z),(x,y-.033,z),.093,22 if i%2 else 30,4)


def sun(x,y,z,r):
    rod((x,y,z),(x,y-.055,z),r,28,12)
    rod((x,y-.051,z),(x,y-.084,z),r*.581,30,12)
    for i in range(12):
        a=tau*i/12
        u,v=cos(a)*r,sin(a)*r
        rod((x+u*.68,y-.053,z+v*.68),(x+u*.956,y-.053,z+v*.956),r*.088,23,5)

def floor():
    box(0,0,.049,3,3,.098,17)
    for i in range(5):
        for j in range(5):
            box((i-2)*.6,(j-2)*.6,.105,.599,.599,.03,21 if (i+j)%2 else 20)


def arcade():
    for s in sides:
        for t in sides:
            x,y=1.246*s,1.224*t
            pot(x,y,0,[(0,.199),(.266,.251),(.376,.157),(2.048,.14),(2.261,.207)],19,8)
            for h in (.324,1.894):
                pot(x,y,h,[(0,.172),(.097,.173)],25,8)
        box(0,s*1.224,2.298,3,.388,.204,18)
        box(s*1.244,0,2.302,.268,2.42,.16,29)
    band(2.299,-1.414,11,2.967)


def base():
    box(0,0,.071,3,3,.142,24)
    box(0,0,.196,2.937,2.94,.136,22)
    band(.195,-1.469,13,2.901)


def dome():
    base()
    pot(0,0,.237,[(0,1.329),(.251,1.241),(.688,.864),(.937,.229)],19,12)
    for i in range(12):
        a=tau*i/12
        u,v=cos(a),sin(a)
        rod((u*1.227,v*1.227,.478),(u*.807,v*.807,.952),.054,30,6)
    pot(0,0,1.122,[(0,.277),(.073,.38),(.219,.118)],31,12)


def lantern():
    base()
    loft([[(x*w,y*w,z) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]
          for z,w in ((.231,1.451),(.718,.739))],29)
    for s in sides:
        for t in sides:
            box(.559*s,.559*t,.928,.167,.167,.434,24)
    box(0,0,1.186,1.597,1.514,.149,21)
    pot(0,0,1.228,[(0,.69),(.327,.191)],28,8)


def hood():
    base()
    box(0,0,.762,1.419,1.234,1.052,20)
    sun(0,-.611,.742,.427)
    for s in sides:
        for i in range(4):
            box(s*.728,0,.542+.169*i,.076,.926,.079,24)
    box(0,0,1.323,1.648,1.599,.113,29)


def cup():
    pot(0,0,0,[(0,.323),(.317,.179),(.508,.273)],20,8)
    pot(0,0,.471,[(0,.289),(.084,.277)],25,8)
    pot(0,0,.549,[(0,.186),(.024,.178)],16,8)


def horns():
    box(0,0,.082,.947,.507,.164,29)
    for s in sides:
        rings([(s*.191,0,.119,.141,.151),(s*.241,0,.519,.091,.098),
               (s*.398,0,.648,.116,.123)],22)
        pot(.388*s,0,.632,[(0,.147),(.061,.148)],25,6)


def bell():
    pot(0,0,0,[(0,.293),(.126,.211),(.437,.198)],18,8)
    for s in sides:
        box(s*.138,0,.491,.088,.096,.177,25)
    pot(0,0,.566,[(0,.316),(.104,.291),(.358,.041)],30,10)

items = {
    floor: ("Checker clay patio","paving",(3,.12,3),[(x,0,0,0) for x in (-3,0,3)]),
    arcade: ("Azure band arcade","columns",None,[(x,0,0.12,0) for x in (-3,0,3)]),
    lantern: ("Vent lantern roof","smoke outlet",(3,1.555,3),(-3,0,2.52,0)),
    dome: ("Sunburst dome","roof",(3,1.341,3),(0,0,2.52,0)),
    hood: ("Medallion wind hood","chimney",(3,1.38,3),(3,0,2.52,0)),
    cup: ("Open cup cap","vent",(.646,.573,.646),(-3,-1.116,0.12,0)),
    horns: ("Paired horn outlets","caps",(.978,.693,.507),(0,-1.089,0.12,0)),
    bell: ("Ochre bell cap","smoke cap",(.632,.924,.632),(3,-1.117,0.12,0)),
}
proxies = {"arcade":[proxy(s*1.246,1.104,t*1.224,.421,2.208,.416) for s in sides for t in sides]
                      +[proxy(0,2.298,0,3,.204,2.812)]}
route = [(-4.128,0),(4.128,0)]
route_height = 1.030
