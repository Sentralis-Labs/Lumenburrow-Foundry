"""Theater Trapdoors and Lift Platforms. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("18181f 23252d 40424a 63626a 939091 a9a399 e2d8ba fff1ca 531f31 84243e b44251 f7c34d 492e24 624332 90593c ae7350".split())
theme = ["theatre","stage","backstage"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Theater Trapdoors and Lift Platforms"


def apron():
    box(0,0,.064,3,3,.128,16)
    for s in sides:
        box(0,s*1.394,.421,3,.176,.637,28)
        box(0,s*1.408,.752,3,.169,.098,18)
        for x in (-1.26,0,1.26):
            box(x,s*1.487,.436,.14,.026,.584,17)


def hatch():
    apron()
    for s in sides:
        box(s*1.142,0,.835,.716,3,.13,29)
        box(0,s*1.195,.842,1.568,.61,.116,30)
        box(s*.393,0,.829,.782,1.773,.142,28)
        for y in (-.794,.794):
            box(s*.816,y,.896,.228,.132,.024,19)
            box(s*.816,y,.908,.061,.146,.014,27)


def lift():
    box(0,0,.083,3,3,.166,16)
    for s in sides:
        for t in sides:
            rod((1.215*s,t*1.196,.117),(-1.215*s,t*1.196,.767),.106,19)
        rod((0,s*1.196,.449),(0,s*1.35,.449),.137,27,8)
    box(0,0,.771,3,3,.119,17)
    for i in range(12):
        box((i-5.5)*.25,0,.864,.247,3,.072,29+i%3)


def slot():
    apron()
    box(0,-.34,.837,3,2.32,.126,29)
    box(0,1.397,.837,3,.206,.126,29)
    for s in sides:
        box(s*1.18,1.057,.834,.64,.474,.132,30)
        box(s*.86,.288,.439,.155,2.301,.689,17)
    for i in range(9):
        box((i-4)*.195,1.057,.192,.091,.589,.134,19)


def panel():
    box(0,0,.039,1.737,.114,.078,16)
    box(0,.027,.339,1.712,.058,.612,28)
    for s in sides:
        box(s*.626,-.016,.351,.111,.054,.589,19)
    box(0,-.016,.615,1.714,.053,.059,27)


def rail():
    for s in sides:
        box(s*1.033,0,.041,.225,.243,.082,16)
        box(s*1.033,0,.538,.087,.079,.988,17)
    for i in range(2):
        box(0,0,.557+.487*i,2.179,.094,.081,27 if i else 24)
    for i in range(7):
        box((i-3)*.29,0,1.045,.094,.097,.086,16)


def bellows():
    for i in range(5):
        rings([(0,0,i*.131,.38,.14),(0,0,i*.131+.068,.534,.228),
               (0,0,(i+1)*.131,.38,.14)],24+i%2,8)
    box(0,0,.689,1.014,.391,.079,18)


def pedal():
    box(0,0,.033,.62,.431,.066,16)
    for s in sides:
        rod((.145*s,-.18,.092),(.145*s,.163,.155),.106,27 if s>0 else 25)
    box(0,.159,.131,.604,.097,.234,17)


def limit():
    box(0,0,.034,.622,.349,.068,17)
    box(-.216,0,.423,.113,.125,.766,19)
    for z in (.24,.746):
        box(-.107,0,z,.372,.18,.08,27)
        rod((.031,0,z),(.209,0,z+.082),.036,17)
        rod((.204,-.051,z+.079),(.204,.051,z+.079),.074,25,8)

items = {
    hatch: ("Paired trap leaves","floor hatch",(3,.9,3),(-3,0,0,0)),
    lift: ("Scissor platform","stage lift",(3,.9,3),(0,0,0,0)),
    slot: ("Open slot deck","scenery cut",None,(3,0,0,0)),
    rail: ("Removable trap guard","barrier",(2.17,1.085,.242),(-3,1.177,0.9,0)),
    bellows: ("Pleated lift skirt","concertina",(1,.729,.391),(0,1.057,0.9,0)),
    panel: ("Raised slot flap","cover",(1.737,.645,.117),(3,0.758,0.9,0)),
    pedal: ("Paired release pedals","switch",(.62,.248,.431),(-3,-1.138,0.9,0)),
    limit: ("Twin travel stops","limit switch",(.622,.81,.349),(3,-1.062,0.9,0)),
}
proxies = {"slot":[proxy(0,.45,.34,3,.9,2.32),proxy(0,.45,-1.397,3,.9,.206),
                   proxy(0,.064,-1.057,1.72,.128,.474)]+[proxy(s*1.18,.45,-1.057,.64,.9,.474) for s in sides]}
route = [(-4.128,0),(4.128,0)]
route_height = 1.810
