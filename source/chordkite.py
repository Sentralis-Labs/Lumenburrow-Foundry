from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("402345 763858 aa454c dc5c45 f88447 ffa852 ffd884 fff0b4 123947 12635f 28966f 7bc45a d9e764 d82962 ff6083 ffb591".split())
theme=["stylized","temple","wind"]


palette.extend("123350 256781 28a6a7 70e0cd c7ffde b15b30 db8c39 ffc14f".split())


title="Stylized Wind Sculptures"
category="equipment"


def stand():
    pot(0,0,0,[(0,.386),(.073,.394),(.162,.283)],32,10)
    pot(0,0,.134,[(0,.241),(.101,.224)],39,10)


def mast(h):
    stand()
    pot(0,0,.206,[(0,.076),(h-.206,.053)],37,8)


def bell():
    mast(1.674)
    box(0,-.161,1.577,.117,.423,.083,38)
    rod((0,-.342,1.592),(0,-.342,1.312),.021,32,5)
    pot(0,-.342,.793,[(0,.256),(.087,.262),(.187,.176),(.49,.127),(.564,.042)],34,10)
    rod((0,-.342,.857),(0,-.342,.624),.037,38,6)
    pot(0,-.342,.536,[(0,.052),(.083,.071),(.136,.047)],39,6)


def chime():
    mast(1.622)
    box(0,-.093,1.536,1.28,.219,.112,33)
    for j in range(5):
        h=.616+j*.107
        x=(j-2)*.257
        rod((x,-.172,1.545),(x,-.172,1.317),.018,32,5)
        pot(x,-.172,h,[(0,.068),(.076,.075),(1.352-h,.061)],39 if j%2 else 38,7)


def vane():
    mast(1.771)
    box(0,0,1.404,1.398,.075,.068,39)
    for j in range(3):
        box(-.534+j*.123,0,1.405,.079,.098,.556-.072*j,33+j)
    for s in (-1,1):
        rod((.392,0,1.405+.243*s),(.711,0,1.405),.053,39,6)
    pot(0,0,1.704,[(0,.136),(.139,.084),(.192,.033)],34,6)


def kite():
    mast(1.181)
    for s in (-1,1):
        loft([[(0,y,.574),(.465*s,y,1.247),(0,y,1.713)][::s] for y in (-.142,-.033)],29 if s>0 else 30)
    rod((0,-.089,.637),(0,-.089,.287),.024,37,5)
    box(0,-.091,.334,.116,.069,.168,39)
    rod((0,-.131,1.179),(0,-.198,1.179),.126,39,6)


def wheel():
    mast(1.223)
    rod((0,0,1.064),(0,-.227,1.064),.121,39,8)
    for j in range(8):
        a=j*pi/4
        def q(u,r,y):
            return (r*cos(u),y,1.064+r*sin(u))
        loft([[q(a,.077,y),q(a,.636,y),q(a+.395,.525,y)] for y in (-.193,-.139)],(34,35,39,30)[j%4])


def ribbons():
    mast(1.783)
    for i in range(3):
        for j in range(4):
            z=1.668-i*.377
            box(.075+j*.158,-.032-.075*sin(j*2+i),z-.056*j,.177,.124,.181,34+i)
    pot(0,0,1.764,[(0,.127),(.127,.046)],39,6)


items={
    bell:("Prayer bell","bell",(.447,1.592,.659),(-2.263,1.681,0,0)),
    chime:("Five note chimes","chimes",(.531,1.558,.439),(0,1.681,0,0)),
    vane:("Feather arrow","vane",(.479,1.783,.435),(2.263,1.681,0,0)),
    kite:("Crimson kite","kite",(.617,1.55,.436),(-2.263,-1.681,0,0)),
    wheel:("Sun fan","pinwheel",(.768,1.576,.414),(0,-1.681,0,0)),
    ribbons:("Ribbon standard","banners",(.488,1.802,.402),(2.263,-1.681,0,0)),
}
route=[(-3.552,0),(3.533,0)]
