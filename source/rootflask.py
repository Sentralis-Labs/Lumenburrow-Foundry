"""Suspended Root Vessels and Enchanted Planters. Modular game scenery."""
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

title = "Suspended Root Vessels and Enchanted Planters"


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


def tendrils(x,y,z,h):
    for i in range(5):
        a=i*tau/5
        u,v=cos(a),sin(a)
        rings([(x+.181*v,y-.181*u,z-h,.013,.013),
               (x+.128*u,y+.128*v,z-h*.534,.039,.035),
               (x+.093*v,y-.093*u,z,.047,.047)],28+i%3,5)


def stone(x,y,z,r):
    pot(x,y,z,[(0,.03),(.733*r,r),(1.239*r,r*.82),(2.19*r,.019)],30,7)

def fan():
    pot(0,0,0,[(0,.461),(.153,.412),(.19,.251)],17,8)
    for s in sides:
        rod((s*.277,0,.122),(s*.574,0,1.397),.096,18,6)
        rod((s*.574,0,1.369),(0,0,1.164),.056,30,6)
    pot(0,0,1.124,[(0,.191),(.21,.281),(.252,.249)],29,8)
    bud(0,0,1.346,1.48)
    tendrils(0,0,1.174,.836)


def twin():
    box(0,0,.091,1.328,.531,.182,18)
    pot(0,0,.154,[(0,.164),(.9,.097),(1.17,.136)],17,7)
    for s in sides:
        x=s*.394
        rod((0,0,1.256),(x,0,1.001),.064,29,6)
        stone(x,0,.909,.148)
        bud(x,0,1.153)
        tendrils(x,0,1.01,.687)


def cage():
    pot(0,0,0,[(0,.386),(.113,.471),(.19,.409)],16,10)
    for i in range(7):
        a=i*tau/7
        rod((.36*cos(a),.36*sin(a),.142),(.293*cos(a+.9),.293*sin(a+.9),1.255),.029,30,6)
    pot(0,0,1.198,[(0,.343),(.19,.413),(.251,.284)],18,10)
    tendrils(0,0,1.257,.924)
    bud(0,0,1.411,1.27)


def pendulum():
    box(0,0,.079,1.254,.472,.158,16)
    for s in sides:
        rod((s*.543,0,.12),(0,0,1.871),.068,18,6)
    rod((0,0,1.85),(0,0,1.074),.032,30,6)
    stone(0,0,.802,.191)
    bud(0,0,1.129,.654)
    tendrils(0,0,.963,.691)


def thimble():
    pot(0,0,0,[(0,.217),(.179,.327),(.409,.314),(.448,.392)],18,7)
    stone(0,0,.411,.232)
    bud(0,0,.809,.813)


def fork():
    pot(0,0,0,[(0,.371),(.157,.291),(.452,.091)],17,8)
    for s in sides:
        knot(s*.226,0,.596,.266)
        rod((0,0,.401),(s*.231,0,.592),.036,29)
        stone(s*.231,0,.493,.101)


def comb():
    box(0,0,.076,.998,.313,.152,16)
    for i in range(7):
        x=(i-3)*.138
        h=.411+.137*cos(i*1.001)
        rod((x,0,.128),(x,0,h),.032,30,6)
        stone(x,0,h-.044,.069)


def pod():
    pot(0,0,0,[(0,.308),(.114,.411),(.293,.144)],16,8)
    knot(0,0,.593,.418)
    bud(0,0,.213,.789)
    pot(0,0,.261,[(0,.077),(.231,.051)],30,6)
    stone(0,0,.396,.196)

items = {
    fan: ("Fan root sling","green fan",(1.189,1.81,.882),(-2.4,1.31,0,0)),
    twin: ("Paired sap crowns","amber twins",(1.328,1.46,.564),(-0.8,1.31,0,0)),
    cage: ("Spiral root cage","hanging roots",(.92,1.805,.897),(0.8,1.31,0,0)),
    pendulum: ("Pendulum sprout","sling",(1.254,1.882,.472),(2.4,1.31,0,0)),
    thimble: ("Amber sprout thimble","bud",(.752,1.061,.733),(-2.4,-1.31,0,0)),
    fork: ("Double knot crystal fork","crystal",(1.012,.895,.666),(-0.8,-1.31,0,0)),
    comb: ("Glowing seed comb","propagation",(.998,.642,.313),(0.8,-1.31,0,0)),
    pod: ("Orbit pod","seed",(.885,1.04,.786),(2.4,-1.31,0,0)),
}
route = [(-2.816,0),(2.816,0)]
