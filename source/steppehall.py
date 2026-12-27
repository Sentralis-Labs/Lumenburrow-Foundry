"""Painted Steppe Meeting House Bays. Modular game scenery."""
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

title = "Painted Steppe Meeting House Bays"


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

def courtyard():
    box(0,0,.045,3,3,.09,18)
    for i in range(6):
        box((i-2.5)*.5,0,.104,.498,3,.032,20 if i%2 else 21)
    for s in sides:
        box(0,s*1.421,.116,3,.068,.017,28)


def clay():
    for s in sides:
        box(s*1.21,0,1.2,.58,.327,2.4,19)
        box(s*1.21,-.178,.32,.544,.061,.64,24)
        box(s*1.21,-.188,1.49,.332,.079,1.437,22)
    box(0,0,2.315,1.84,.327,.17,18)
    band(2.309,-.169,15,2.956)


def council():
    clay()
    for s in sides:
        pot(s*.882,-.133,0,[(0,.127),(.186,.149),(.323,.101),(2.063,.101),(2.22,.148),(2.261,.129)],29,8)
        pot(s*.882,-.133,1.712,[(0,.118),(.141,.118)],31,8)


def lattice():
    clay()
    box(0,0,.349,1.84,.329,.698,22)
    band(.514,-.17,9,1.826)
    for i in range(7):
        x=(i-3)*.261
        pot(x,0,.688,[(0,.094),(.637,.038),(.771,.091),(.95,.046),(1.56,.092)],25,6)


def medallion():
    clay()
    box(0,0,1.12,1.84,.327,2.24,21)
    sun(0,-.147,1.223,.729)
    band(.201,-.167,9,1.801)


def dish():
    pot(0,0,0,[(0,.242),(.078,.172),(.312,.104),(.468,.362)],25,10)
    pot(0,0,.445,[(0,.378),(.082,.375)],31,10)
    for i in range(6):
        a=tau*i/6
        pot(.201*cos(a),.201*sin(a),.507,[(0,.067),(.106,.096),(.165,.041)],28+i%3,7)


def rest():
    box(0,0,.142,1.091,.584,.284,19)
    band(.162,-.284,5,1.067)
    rings([(0,0,.262,.578,.281),(0,0,.361,.629,.334),(0,0,.442,.536,.267)],29,10)


def votive():
    pot(0,0,0,[(0,.24),(.146,.289),(.296,.171),(.817,.116),(.932,.251)],24,8)
    pot(0,0,.915,[(0,.187),(.334,.221),(.469,.139)],31,8)
    pot(0,0,1.36,[(0,.281),(.194,.044)],28,8)


def trim():
    box(0,0,.128,3,.491,.256,22)
    band(.129,-.242,14,3)
    for i in range(7):
        box((i-3)*.429,0,.277,.267,.444,.146,29)

items = {
    courtyard: ("Clay gathering floor","paving",(3,.12,3),[(x,0,0,0) for x in (-3,0,3)]),
    medallion: ("Painted sun panel","wall",(3,2.4,.411),(-3,1.231,0.12,0)),
    council: ("Hall entrance columns","doorway",None,(0,1.231,0.12,0)),
    lattice: ("Spindle village screen","partition",(3,2.4,.432),(3,1.231,0.12,0)),
    dish: ("Ceremonial fruit stand","offering",(.736,.672,.736),(-3,-1.091,0.12,0)),
    rest: ("Lapis banded footrest","seat",(1.179,.442,.643),(0,-1.091,0.12,0)),
    votive: ("Votive beacon","lantern",(.568,1.554,.568),(3,-1.091,0.12,0)),
    trim: ("Parapet border","trim",(3,.35,.491),[(x,1.231,2.52,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.030
proxies = {"council":[proxy(s*1.131,1.2,0,.738,2.4,.419) for s in sides]+[proxy(0,2.315,0,1.542,.17,.327)]}