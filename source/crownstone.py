"""Medieval Royal Mint Hall. Three metre masonry bays."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("282434 4a3b48 665364 92777a c99873 e6c59b f8e2b3 462529 733e31 a6603b 234442 387369 a6542b d99430 f6ca5b b6d0ca".split())
theme=["medieval","mint","trade"]
title="Medieval Royal Mint Hall"
category="structure"


def cap():
    box(0,0,3.036,3,.451,.328,23)
    box(0,-.237,3.041,3,.069,.076,29)


def pier(x,w):
    box(x,0,1.431,w-.068,.363,2.862,18)
    for i in range(8):
        box(x,0,.178+.357*i,w,.441,.342,19+i%2)
    for z in (.138,2.738):
        box(x,0,z,w+.06,.537,.256,21)


def gate():
    cap()
    for s in (-1,1):
        pier(1.192*s,.556)
        rod((1.025*s,0,2.196),(.507*s,0,2.89),.134,24)
    box(0,0,2.804,1.981,.411,.142,24)
    rod((0,-.239,2.857),(0,-.318,2.857),.241,29,8)
    rod((0,-.303,2.857),(0,-.358,2.857),.146,30,4)


def wall():
    box(0,0,1.448,2.998,.334,2.896,18)
    cap()
    for i in range(8):
        count=4+i%2
        for j in range(count):
            box(-1.5+3*(j+.5)/count,0,.183+.357*i,3/count-.018,.415,.336,19+(i+j)%2)


def wicket():
    cap()
    for s in (-1,1):
        pier(1.183*s,.572)
    box(0,0,.51,1.929,.423,1.02,19)
    box(0,-.138,1.015,2.147,.852,.116,25)
    for i in range(7):
        x=(i-3)*.244
        box(x,0,2.028 if i in (2,3,4) else 1.923,.055,.087,1.741 if i in (2,3,4) else 1.932,16)
    box(0,0,2.384,1.916,.106,.076,17)
    box(0,0,1.391,1.938,.111,.068,17)


def vault():
    cap()
    for s in (-1,1):
        pier(1.231*s,.468)
    box(0,0,1.447,2.172,.342,2.894,23)
    for i in range(9):
        box((i-4)*.223,-.169,1.375,.209,.113,2.746,24+i%2)
    for z in (.274,1.344,2.428):
        box(0,-.239,z,2.096,.109,.159,16)
        for s in (-1,1):
            rod((s*.847,-.281,z),(s*.847,-.329,z),.066,29,6)
    rod((0,-.247,1.344),(0,-.36,1.344),.391,17,8)
    rod((0,-.352,1.344),(0,-.407,1.344),.231,29,8)
    box(0,-.411,1.328,.067,.059,.213,16)


def pane():
    cap()
    for s in (-1,1):
        pier(1.024*s,.885)
    box(0,0,.726,1.416,.403,1.452,19)
    box(0,0,2.139,1.349,.124,1.562,26)
    for x in (-.402,0,.402):
        box(x,-.092,2.142,.075,.111,1.551,30)
    for z in (1.499,2.125,2.725):
        box(0,-.143,z,1.258,.117,.061,29)
    box(0,0,1.431,1.497,.681,.155,21)


def corner():
    pier(0,.654)
    box(0,0,3.016,.832,.813,.368,23)
    for s in (-1,1):
        box(.291*s,0,1.432,.105,.548,2.291,24)
    rod((0,-.207,1.837),(0,-.314,1.837),.249,29,6)


items={
    gate:("Coin hall portal","oak braces",None,(0,0,0,0)),
    wall:("Bonded wall","ashlar courses",(3,3.2,.452),(-3,0,0,0)),
    wicket:("Cashier grille","payment opening",(3,3.2,.614),(3,0,0,0)),
    vault:("Treasury door","barred oak",(3,3.2,.646),(-3,4,0,0)),
    pane:("Clerestory","gilt window",(3,3.2,.53),(3,4,0,0)),
    corner:("Hall pier","coin crest",(.713,3.2,.639),(5.36,2,0,0)),
}
proxies={"gate":[proxy(s*1.19,1.6,0,.62,3.2,.54) for s in (-1,1)]+[proxy(0,2.763,0,1.775,.874,.451)]}
route=[(0,-3.91),(0,5.05)]
