"""Fly Loft Guides and Counterweight Racks. Modular game scenery."""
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

title = "Fly Loft Guides and Counterweight Racks"

def deck():
    for s in sides:
        box(0,s*1.299,.391,3,.161,.782,17)
        for x in (-1,0,1):
            box(x,s*1.371,.347,.437,.161,.694,18)
    for i in range(10):
        box((i-4.5)*.3,0,.837,.297,3,.126,28+i%3)


def gate():
    box(0,0,.103,3,.386,.206,16)
    box(0,0,3.173,3,.383,.154,18)
    for s in sides:
        box(s*1.414,0,1.65,.157,.266,2.99,17)


def arbor():
    gate()
    for x in (-.87,0,.87):
        for s in sides:
            box(x+s*.286,0,1.625,.038,.068,3.011,19)
        low = 1.217+x
        for i in range(9):
            box(x,0,low+i*.121,.612,.23,.118,17+i%2)
        box(x,0,low-.065,.659,.246,.061,27)


def guides():
    gate()
    for i in range(9):
        x = (i-4)*.29
        box(x,.076,1.634,.056,.068,3.028,20)
        rod((x,-.09,2.755),(x,.113,2.755),.138,29,10)
        rod((x-.097,-.029,.179),(x-.097,-.029,2.755),.023,22,6)


def diagonal():
    gate()
    for s in sides:
        rod((1.422*s,0,.181),(-1.422*s,0,3.171),.118,19)
    box(0,-.099,1.657,.619,.079,.526,24)
    for s in sides:
        box(0,-.14,1.657+s*.157,.437,.02,.069,27)


def pile():
    for i in range(6):
        box(0,0,.073+i*.146,1.103,.312,.146,18 if i%2 else 17)
        for s in sides:
            box(s*.347,-.155,.073+i*.146,.171,.019,.059,20)


def locks():
    for s in sides:
        box(s*.685,0,.051,.347,.277,.102,16)
        box(s*.685,0,.417,.106,.111,.737,18)
    box(0,0,.788,1.812,.142,.126,29)
    for i in range(6):
        x = (i-2.5)*.257
        rod((x,0,.791),(x,-.168,1.074),.046,19)
        box(x,-.168,1.072,.094,.131,.185,25 if i%2 else 27)


def loftbar():
    box(0,0,.079,3,.391,.158,16)
    for i in range(5):
        x=(i-2)*.56
        for s in sides:
            box(x,s*.131,.276,.163,.043,.283,19)
        rod((x,-.136,.382),(x,.136,.382),.211,29,12)
        rod((x,-.209,.382),(x,.209,.382),.062,27,8)


def pinrail():
    for s in sides:
        box(s*.868,0,.394,.147,.133,.788,28)
    box(0,0,.828,2.072,.283,.107,30)
    for i in range(7):
        pot((i-3)*.23,0,.681,[(0,.033),(.236,.043),(.364,.055),(.411,.037)],31,6)

items = {
    deck: ("Fly floor","platform",(3,.9,3),[(x,0,0,0) for x in (-3,0,3)]),
    arbor: ("Loaded arbor tracks","sliding weights",(3,3.25,.36),(-3,1.144,0.9,0)),
    guides: ("Nine line rope bank","rope guides",(3,3.25,.37),(0,1.144,0.9,0)),
    diagonal: ("Braced end frame","rack support",(3,3.25,.38),(3,1.144,0.9,0)),
    pile: ("Reserve weight stack","iron weights",(1.103,.876,.312),(-3,-1.012,0.9,0)),
    locks: ("Rope lock levers","lock station",(1.812,1.151,.351),(0,-1.098,0.9,0)),
    pinrail: ("Belaying pins","rope rail",(2.072,1.092,.283),(3,-1.122,0.9,0)),
    loftbar: ("Overhead sheave bank","pulleys",(3,.593,.391),[(x,1.144,4.15,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.810
