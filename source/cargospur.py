"""Retro Orbital Freight Siding and Transfer Rails. Modular game scenery."""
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

title = "Retro Orbital Freight Siding and Transfer Rails"


def track():
    box(0,0,.069,3,3,.138,17)
    for s in sides:
        box(0,s*.97,.196,3,.143,.124,16)
        box(0,s*.97,.273,3,.221,.074,20)
        box(0,s*.86,.261,3,.047,.048,25)
        box(0,s*1.292,.154,3,.416,.052,18)


def brake():
    track()
    box(0,0,.151,3,1.774,.058,18)
    for s in sides:
        for i in range(6):
            x=(i-2.5)*.487
            box(x,s*.774,.198,.332,.126,.079,22)


def roller():
    track()
    for i in range(12):
        x = (i-5.5)*.246
        rod((x,-.854,.078),(x,.854,.078),.106,18 if i%2 else 19,8)


def transfer():
    track()
    for i in range(6):
        y=(i-2.5)*.28
        box(0,y,.157,3,.278,.046,24 if i in (0,5) else 18)
    for i in range(5):
        box((i-2)*.587,.771,.183,.379,.116,.052,26)


def stop():
    box(0,0,.086,1.112,.291,.172,16)
    for s in sides:
        box(.382*s,0,.252,.162,.176,.329,19)
        box(.382*s,0,.476,.311,.236,.227,28)
        box(.382*s,-.13,.489,.218,.067,.092,17)


def tug():
    box(0,0,.062,1.322,.322,.124,17)
    for s in sides:
        box(s*.556,0,.216,.117,.178,.287,19)
    rod((-.61,0,.327),(.61,0,.327),.109,25,8)
    for x in (-.229,0,.229):
        rod((x-.054,0,.327),(x+.054,0,.327),.128,16,8)


def mast():
    box(0,0,.086,.433,.341,.172,17)
    box(0,0,.907,.179,.149,1.559,18)
    for i in range(3):
        box(0,0,1.156+i*.263,.529,.279,.216,16)
        box(0,-.143,1.156+i*.263,.361,.073,.108,22+i*3)


def shoe():
    box(0,0,.079,1.384,.291,.158,19)
    for i in range(5):
        x=(i-2)*.271
        box(x,0,.193+i*.101,.191,.174,.19+i*.202,17)
        box(x,0,.314+i*.202,.214,.218,.095,25)


def dock():
    box(0,0,.126,.652,.317,.252,16)
    box(0,0,.443,.494,.237,.442,18)
    box(0,0,.713,.861,.284,.206,24)
    for i in range(5):
        box((i-2)*.153,-.142,.713,.084,.037,.102,26)

items = {
    brake: ("Magnetic brake bed","track",(3,.18,3),(-3,0,0,0)),
    transfer: ("Transfer belt deck","freight rail",(3,.18,3),(0,0,0,0)),
    roller: ("Roller approach track","siding",(3,.18,3),(3,0,0,0)),
    stop: ("Paired stop shoes","restraint",(1.112,.589,.291),(-3,1.292,0.18,0)),
    tug: ("Pull drum stand","transfer drum",(1.322,.449,.322),(0,1.292,0.18,0)),
    mast: ("Stacked dispatch signal","signal",(.529,1.79,.341),(3,1.292,0.18,0)),
    shoe: ("Progressive cargo wedge","load restraint",(1.384,1.168,.291),(-3,-1.292,0.18,0)),
    dock: ("Induction pickup","energy rail",(.861,.816,.317),(3,-1.292,0.18,0)),
}
proxies = {slug:[proxy(0,.09,0,3,.18,3)]+[proxy(0,.245,s*.97,3,.13,.221) for s in sides]
           for slug in ("brake","transfer","roller")}
route = [(-4.128,0),(4.128,0)]
route_height = 1.090
