"""Moonwater Collectors and Dew Catchers. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("29152b 43263f 613750 774a62 94677e 9a757b f3d5a5 fff4d3 15382b 137466 28a292 71cfb0 724022 aa6d31 e5ab47 ffd871".split())
theme = ["fantasy","garden","enchanted"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Moonwater Collectors and Dew Catchers"


def bud(x,y,z,size=1):
    for i in range(5):
        a=i*tau/5
        u,v=size*cos(a),size*sin(a)
        rings([(x,y,z,.035,.035),(x+.188*u,y+.188*v,z+.147*size,.123*size,.112*size),
               (x+.291*u,y+.291*v,z+.31*size,.009,.009)],24+i%4,5)


def knot(x,y,z,r):
    def p(i):
        return x+r*cos(tau*i/8),y+.049*cos(i*tau/4),z+r*sin(tau*i/8)
    for i in range(8):
        rod(p(i),p(i+1),.037,29+i%2,5)


def stone(x,y,z,r):
    pot(x,y,z,[(0,.03),(.733*r,r),(1.239*r,r*.82),(2.19*r,.019)],30,7)

def pool(x,y,z,r):
    pot(x,y,z,[(0,r*.471),(.174,r),(.217,r*.986)],17,10)
    pot(x,y,z+.174,[(0,r*1.011),(.059,r*1.022)],30,10)
    pot(x,y,z+.224,[(0,r*.909),(.019,r*.882)],26,10)


def net():
    pool(0,0,0,.469)
    for s in sides:
        rod((s*.322,0,.131),(s*.549,0,1.946),.071,18,6)
    for i in range(6):
        z=.712+i*.179
        w=.329+z*.117
        rod((-w,0,z),(w,0,z),.021,30,6)
    for i in range(7):
        x=(i-3)*.122
        rod((x,0,.524),(x,0,1.649),.019,29,6)
        stone(x,0,.432+.031*(i%3),.061)


def antler():
    pool(0,0,0,.511)
    pot(0,0,.213,[(0,.109),(.912,.071),(1.41,.024)],18,6)
    for s in sides:
        for i in range(3):
            x=s*(.584-.105*i)
            z=1.084+.291*i
            rod((0,0,z-.426),(x,0,z),.053,29,6)
            rod((x,0,z),(x,0,z-.307),.025,30)
            stone(x,0,z-.407,.083)


def lens():
    pot(0,0,0,[(0,.341),(.103,.382),(.741,.116)],17,8)
    pool(0,0,.713,.438)
    knot(0,0,1.418,.516)
    knot(0,0,1.418,.462)
    rod((0,-.049,1.956),(0,0,1.519),.024,30,6)
    stone(0,0,1.174,.211)


def tower():
    pot(0,0,0,[(0,.339),(.19,.422),(1.681,.067)],16,8)
    for i in range(4):
        z=.307+i*.413
        r=.553-i*.072
        pool(0,0,z,r)
    bud(0,0,1.721,.804)


def descent():
    for i in range(3):
        x=(i-1)*.414
        if i:
            box(x,0,.119*i,.379,.382,.238*i,17)
        pool(x,0,.231*i,.256)
        if i:
            rod((x,0,.182+.231*i),(x-.299,0,.003+.231*i),.048,30,6)


def spiral():
    pool(0,0,0,.444)
    def pt(i):
        a=i*tau/9
        return .318*cos(a),.318*sin(a),.209+.032*i
    for i in range(19):
        rod(pt(i),pt(i+1),.055,29+i%2,6)
    stone(*pt(19),.141)


def prism():
    box(0,0,.054,.92,.462,.108,16)
    for s in sides:
        rod((s*.377,0,.082),(s*.221,0,.479),.054,29)
    rings([(0,0,.223,.101,.076),(0,0,.567,.383,.211),(0,0,.691,.333,.178)],27,5)
    pot(0,0,.089,[(0,.145),(.133,.083),(.191,.078)],30,8)


def funnel():
    pot(0,0,0,[(0,.318),(.126,.287),(.342,.111)],17,8)
    bud(0,0,.316,1.46)
    pool(0,0,.374,.241)

items = {
    net: ("Gilded dew mesh","dew screen",(1.19,1.954,.87),(-2.4,1.31,0,0)),
    antler: ("Pendant drop branches","dew tree",(1.31,1.714,.981),(-0.8,1.31,0,0)),
    lens: ("Moon lens and catch","lunar lens",(1.096,1.956,.853),(0.8,1.31,0,0)),
    tower: ("Tiered petal fountain","moonwater",(1.104,1.963,1.069),(2.4,1.31,0,0)),
    descent: ("Spillway bowls","cascade",(1.32,.705,.496),(-2.4,-1.31,0,0)),
    spiral: ("Spiral dew gutter","winding drain",(.892,1.11,.882),(-0.8,-1.31,0,0)),
    prism: ("Prism drain","moon prism",(.92,.691,.462),(0.8,-1.31,0,0)),
    funnel: ("Bloom funnel","petal cup",(.817,.774,.814),(2.4,-1.31,0,0)),
}
route = [(-2.816,0),(2.816,0)]
