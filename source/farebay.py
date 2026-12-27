"""Fare Zone Crossings and Passenger Flow Dividers. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("1c242a 2c343b 414e55 616e76 87959d b3bcc1 d7d7cc fff4dd 075654 057f7b 16b1ac 51d8cc b57622 edaa20 ffd356 ffe8a0".split())
theme = ["urban","transit","platform"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Fare Zone Crossings and Passenger Flow Dividers"


def threshold():
    box(0,0,.081,3,3,.162,18)
    for s in sides:
        box(s*.873,0,.169,1.254,3,.022,21)
        box(s*.197,0,.169,.098,3,.022,30)
    box(0,0,.169,.296,3,.022,25)


def split():
    box(0,0,.081,3,3,.162,19)
    for i in range(5):
        y=(i-2)*.6
        box(-.561,y,.169,1.878,.599,.022,22)
        box(1.109,y,.169,.782,.599,.022,20)
        box(.548,y,.169,.34,.599,.022,26 if i%2 else 17)


def flow():
    box(0,0,.077,3,3,.154,17)
    for i in range(3):
        x = (i-1)*.932
        loft([[(x+u,y,z) for u,y in ((-.442,-.594),(.442,0),(-.442,.594))]
              for z in (.153,.18)],25)
        for s in sides:
            box(x,s*1.053,.167,.883,.89,.026,21)


def fin():
    box(0,0,.057,1.834,.439,.114,17)
    for i in range(7):
        x=(i-3)*.238
        box(x,0,.701+i*.063,.157,.155,1.249+i*.126,24+i%3)
        box(x,0,1.337+i*.126,.167,.166,.041,22)


def reader():
    box(0,0,.066,.49,.394,.132,16)
    loft([[(-w,-d,z),(w,-d,z),(w,d,z),(-w,d,z)] for w,d,z in
          ((.163,.101,.112),(.132,.095,.877),(.237,.166,1.021),(.237,.166,1.223))],25)
    box(0,-.169,1.123,.391,.028,.164,16)
    box(0,-.188,1.125,.216,.016,.047,30)


def baffle():
    box(0,0,.074,2.18,.341,.148,18)
    for i in range(13):
        box((i-6)*.163,.053*sin(i*.712),.556,.103,.118,.853,19 if i%2 else 21)
    box(0,0,.987,2.173,.244,.067,25)


def fork():
    box(0,0,.063,.64,.322,.126,18)
    for s in sides:
        rod((0,0,.105),(.66*s,0,.977),.081,20)
        box(.638*s,0,.978,.586,.174,.311,24)
        rod((.49*s,-.091,.981),(.757*s,-.091,.981),.043,23)
        for t in sides:
            rod((.743*s,-.09,.981),(.675*s,-.09,.981+t*.076),.031,23)


def hoop():
    for s in sides:
        box(s*.819,0,.049,.224,.243,.098,17)
        box(s*.819,0,.357,.097,.097,.576,20)
        rod((s*.819,0,.631),(s*.528,0,.882),.086,25)
    box(0,0,.882,1.098,.133,.107,26)
    box(0,0,.582,.337,.071,.563,29)

items = {
    split: ("Alternating zone tiles","paid border",(3,.18,3),(-3,0,0,0)),
    threshold: ("Double inset threshold","fare boundary",(3,.18,3),(0,0,0,0)),
    flow: ("Inlaid flow arrows","direction tiles",(3,.18,3),(3,0,0,0)),
    fin: ("Rising divider fins","lane divider",(1.834,1.824,.439),(-3,1.131,0.18,0)),
    reader: ("Tap out pedestal","transfer reader",(.49,1.223,.394),(0,1.058,0.18,0)),
    baffle: ("Waving louver divider","lane baffle",(2.18,1.021,.341),(3,1.092,0.18,0)),
    fork: ("Branching route blades","split indicator",(.812,1.14,.322),(-3,-1.064,0.18,0)),
    hoop: ("Low return hoop","lane return",(1.864,.935,.243),(3,-1.141,0.18,0)),
}

route = [(-4.128,0),(4.128,0)]
route_height = 1.090
