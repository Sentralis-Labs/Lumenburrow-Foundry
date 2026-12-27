"""Retro Outpost Freight and Sample Bays. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("17152d 282655 484381 7168a4 c0bade fff5ce db2868 ff69ae 136e91 24c6d8 8affee f97445 ffbc31 ffe371 7154cf bcaaff".split())
theme = ["retro","transport","orbital"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Retro Outpost Freight and Sample Bays"


def platform():
    box(0,0,.081,3,3,.162,17)
    for i in range(7):
        box((i-3)*.427,0,.166,.419,3,.028,18 if i%2 else 19)
    for s in sides:
        box(0,s*.779,.181,3,.091,.016,25)


def hull():
    for s in sides:
        box(s*1.37,0,1.4,.26,.544,2.8,16)
        box(s*1.224,-.111,1.4,.207,.391,2.603,18)
        box(s*1.311,-.311,1.421,.224,.05,1.778,22)
        for z in (.173,2.629):
            box(s*1.183,0,z,.326,.477,.333,17)
    box(0,0,2.671,2.528,.414,.258,18)


def isolation():
    hull()
    box(0,0,1.293,2.38,.211,2.551,17)
    for i in range(3):
        for j in range(2):
            x,z=(i-1)*.674,.694+j*1.093
            box(x,-.139,z,.608,.173,.975,24)
            box(x,-.24,z,.461,.081,.671,16)
            box(x,-.285,z+.183,.34,.037,.162,25)
            box(x,-.292,z-.191,.209,.04,.059,28)


def scanner():
    hull()
    for s in sides:
        for i in range(6):
            box(s*1.052,0,.581+i*.281,.138,.397,.128,26)
        box(s*.913,0,2.438,.331,.419,.211,19)
    box(0,-.226,2.66,1.478,.123,.149,25)


def recharge():
    hull()
    box(0,0,1.302,2.391,.118,2.488,16)
    box(0,0,.173,2.478,.471,.346,18)
    for i in range(4):
        x=(i-1.5)*.484
        box(x,-.116,1.363,.323,.191,1.812,17)
        pot(x,-.199,.632,[(0,.129),(1.477,.129)],25 if i%2 else 22,8)
        for h in (.523,2.034):
            box(x,-.2,h,.382,.331,.211,19)


def case():
    box(0,0,.331,1.117,.547,.662,18)
    for s in sides:
        box(s*.387,0,.363,.081,.591,.725,28)
    box(0,-.289,.341,.411,.097,.241,16)
    box(0,-.341,.381,.263,.027,.074,26)


def claw():
    box(0,0,.086,1.427,.403,.172,17)
    for s in sides:
        box(s*.601,0,.283,.168,.268,.416,19)
        box(s*.493,0,.493,.369,.316,.128,28)


def spray():
    box(0,0,.067,.652,.479,.134,17)
    for s in sides:
        pot(s*.165,0,.113,[(0,.141),(.649,.141),(.728,.077)],24,8)
    box(0,0,.876,.419,.196,.127,25)
    rod((0,0,.891),(0,-.263,1.118),.091,17,6)


def rail():
    box(0,0,.117,3,.424,.234,17)
    for i in range(6):
        x=(i-2.5)*.471
        box(x,-.227,.101,.356,.057,.158,24)
        box(x,-.262,.11,.247,.027,.069,26)
        box(x,0,.281,.137,.364,.144,19)

items = {
    platform: ("Indigo transfer floor","deck",(3,.18,3),[(x,0,0,0) for x in (-3,0,3)]),
    isolation: ("Sample isolation lockers","archive",(3,2.8,.577),(-3,1.19,0.18,0)),
    scanner: ("Freight scan opening","sensors",None,(0,1.19,0.18,0)),
    recharge: ("Cell charging recess","power",(3,2.8,.648),(3,1.19,0.18,0)),
    case: ("Sealed research case","cargo",(1.117,.725,.591),(-3,-1.126,0.18,0)),
    claw: ("Open restraint jaws","grab",(1.427,.557,.403),(0,-1.126,0.18,0)),
    spray: ("Decontamination spray","wash",(.652,1.118,.479),(3,-1.126,0.18,0)),
    rail: ("Ceiling scan strip","lamp",(3,.353,.477),[(x,1.19,2.98,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.090
proxies = {"scanner":[proxy(s*1.239,1.26,0,.522,2.52,.618) for s in sides]+[proxy(0,2.567,0,2.18,.466,.471)]}