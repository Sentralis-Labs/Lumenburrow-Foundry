"""Cozy Canal Lanterns. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["cozy","tea","canal"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("452932 704437 9e6945 c68e53 eaaa6d fff0d2 376258 709b6e f4c465 695664 b9d6a2 e68777".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def pillow(x,y,z,w,d,h,c):
    a,b=w*.5,d*.5
    r=min(a,b)*.36
    loft([[(x+u*k,y+v*k,z+t*h)
           for u,v in [(-a,-b+r),(-a+r,-b),(a-r,-b),(a,-b+r),
                       (a,b-r),(a-r,b),(-a+r,b),(-a,b-r)]]
          for k,t in [(.86,0),(1,.27),(.989,.71),(.84,1)]],c)


def bulb(x,y,z,r,c):
    pot(x,y,z,[(0,r*.49),(.86*r,r),(1.61*r,.816*r),(1.94*r,.367*r)],c,8)


def cup(x,y,z,r,c):
    pot(x,y,z,[(0,.541*r),(1.35*r,r)],c,8)
    pot(x,y,z+1.308*r,[(0,.815*r),(.049*r,.824*r)],O,8)
    bend([(x+.633*r,y,z+.31*r),(x+1.34*r,y,z+.762*r),(x+.834*r,y,z+1.08*r)],.16*r,c)

title = "Cozy Canal Lanterns"

def lotus():
    for i in range(8):
        a=pi*i/4
        pillow(.23*cos(a),.23*sin(a),0,.343,.353,.121+i*.004,F if i%2 else S)
    bulb(0,0,.08,.23,G)
    for i in range(7):
        a=2*pi*i/7
        bulb(.227*cos(a),.227*sin(a),.122,.101,C if i%2 else W)
    bulb(0,0,.448,.075,W)


def mooring():
    pot(0,0,0,[(0,.214),(.85,.183)],H,8)
    for i in range(3):
        pot(0,0,.51+i*.059,[(0,.211),(.052,.219)],T,10)
    pot(0,0,.826,[(0,.266),(.103,.297)],S,8)
    bulb(0,0,.903,.206,G)
    pot(0,0,1.223,[(0,.275),(.163,.076)],C,8)
    bulb(0,0,1.367,.074,H)


def bridge():
    for s in sides:
        pot(s*.63,0,0,[(0,.174),(.74,.136)],H,8)
        bulb(s*.63,0,.72,.153,F)
    bend([(.62*cos(i*pi/8),0,.674+.512*sin(i*pi/8)) for i in range(9)],.076,T)
    for i in range(-1,2):
        x=i*.341
        z=1.027-.093*abs(i)
        rod((x,0,z+.139),(x,0,z-.117),.026,O)
        pillow(x,0,z-.347,.231,.208,.249,G if i else W)
        pot(x,0,z-.117,[(0,.174),(.123,.063)],F,8)


def vine():
    pot(0,0,0,[(0,.295),(.199,.237)],H,8)
    bend([(0,0,.147),(-.138,0,.623),(.048,0,1.119),
          (-.021,0,1.756),(.219,0,2.043),(.53,0,2.041),(.63,0,1.831)],.081,O)
    for i in range(7):
        x=.067*cos(i*pi*.61)-.064
        bulb(x,.094*sin(i*pi*.61),.34+i*.187,.147,S if i%2 else F)
    pot(.627,0,1.674,[(0,.289),(.194,.084)],C,8)
    bulb(.627,0,1.277,.223,G)
    bulb(.627,0,1.205,.067,H)


def reading():
    pillow(0,0,0,.685,.43,.127,H)
    bend([(-.141,0,.088),(-.215,0,.518),(.059,0,.783),(.193,0,.733)],.053,S)
    pot(.193,0,.564,[(0,.212),(.236,.103)],W,10)
    pot(.193,0,.54,[(0,.232),(.057,.236)],C,10)
    bulb(.193,0,.405,.111,G)


def potlight():
    pillow(0,0,0,.742,.637,.094,F)
    bulb(0,0,.082,.255,P)
    pot(0,0,.509,[(0,.216),(.093,.111)],C,10)
    bulb(0,0,.585,.069,S)
    bend([(-.209,0,.21),(-.327,0,.366),(-.453,0,.441)],.064,F)
    bend([(.193,0,.214),(.367,0,.159),(.435,0,.353),(.191,0,.408)],.033,H)
    bulb(.367,0,.123,.039,H)
    bulb(.435,0,.312,.039,H)
    for s in sides:
        rod((.074*s,-.198,.369),(.074*s,-.249,.369),.024,O,8)
    bulb(0,-.216,.283,.036,C)


def garland():
    pillow(0,0,0,1.23,.366,.167,H)
    for x in sides:
        pot(x*.519,0,.127,[(0,.071),(.928,.044)],T,8)
        bulb(x*.519,0,1.031,.084,F)
    pts=[(i*.125,0,.78+.014*i*i) for i in range(-4,5)]
    bend(pts,.024,O)
    for i,(x,y,z) in enumerate(pts[1:-1]):
        rod((x,0,z),(x,0,z-.11),.014,H)
        bulb(x,0,z-.164,.063,(G,W,C)[i%3])


def shell():
    pillow(0,0,0,.881,.492,.119,S)
    for i in range(-3,4):
        x=i*.107
        z=.654-.041*i*i
        rod((0,.099,.101),(x,.117,z),.093,C if i%2 else W,8)
        bulb(x,.114,z-.041,.082,C if i%2 else W)
    bulb(0,-.103,.106,.163,G)


items = {
    lotus: ("Floating lotus flame","water",(.606,.312,.611),(-4.5,1.967,0,0)),
    mooring: ("Hooded mooring light","edge",(.412,1.294,.423),(-1.5,1.967,0,0)),
    bridge: ("Bridge lantern string","arc",(1.368,1.056,.341),(1.5,1.967,0,0)),
    vine: ("Ivy lamp post","path",(.56,1.857,.469),(4.5,1.967,0,0)),
    reading: ("Reading shade","night",(.6,.624,.401),(-4.5,-1.967,0,0)),
    potlight: ("Teapot night light","pot",(.701,.545,.567),(-1.5,-1.967,0,0)),
    garland: ("Window light garland","bulb",(1.083,.969,.331),(1.5,-1.967,0,0)),
    shell: ("Shell pearl light","shell",(.771,.537,.418),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
