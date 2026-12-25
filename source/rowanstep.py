"""Rowanstep. Door leaves and stoop fittings for Timbercross."""
from source.mesh import box, rod, loft, pot, palette
from source.collision import box as proxy

palette.extend("6c3630 9c4534 b76539 c48041 29554d 417b68 d48c38".split())
title = "Rowanstep   /   Cottage entry"
category = "structure"
sides = (-1,1)


def porch():
    for i in sides:
        x=i*.802
        box(x,-.456,1.162,.133,.145,2.324,1)
        box(x,-.456,.216,.198,.211,.432,6)
        rod((x,-.456,1.834),(i*.393,-.456,2.261),.071,2)
        box(x,0,2.269,.127,1.31,.119,1)
        rod((i*.963,-.606,2.241),(0,-.606,2.814),.087,1)
        for j in range(4):
            lo=j*.235
            hi=lo+.252
            loft([[(x,y,2.886-abs(x)*.608+z) for x,y in [(min(i*lo,i*hi),-.681),(max(i*lo,i*hi),-.681),
                (max(i*lo,i*hi),.64),(min(i*lo,i*hi),.64)]] for z in (.009*j,.088+.009*j)],17 if j%2 else 16)
    box(0,-.45,2.261,1.74,.151,.164,2)
    box(0,0,2.947,.111,1.354,.112,1)


def fittings():
    for j in range(2):
        z=.348+1.354*j
        box(-.371,-.069,z,.334,.068,.085,5)
        box(-.544,-.07,z,.076,.073,.179,5)
    box(.387,-.067,.971,.127,.065,.223,6)
    rod((.387,-.084,.98),(.387,-.173,.98),.056,15,8)


def entry():
    box(0,0,1.049,1.085,.083,2.098,1)
    for i in sides:
        for k in (-1,1):
            box(.241*i,-.048,1.053+.454*k,.432,.024,.811,19)
            box(.241*i,-.073,1.053+.454*k,.368,.041,.744,2)
    fittings()
    box(0,-.052,.064,1.086,.041,.128,6)


def glazed():
    box(0,0,1.049,1.085,.083,2.098,20)
    for j in range(4):
        box((j-1.5)*.213,-.052,.412,.197,.04,.601,21)
    for i in sides:
        for j in range(3):
            box(.212*i,-.058,1.066+.343*j,.379,.045,.303,12 if j==2 else 11)
    box(0,-.081,.826,1.06,.072,.102,21)
    fittings()


def flowers():
    box(0,0,.138,1.176,.359,.276,2)
    box(0,0,.276,1.216,.391,.058,19)
    box(0,0,.309,1.141,.312,.012,0)
    for i in sides:
        box(.412*i,0,.153,.066,.381,.306,6)
    for j in range(6):
        x=.177*(j-2.5)
        h=.506+.086*(j%2)
        rod((x,0,.311),(x,0,h),.021,14)
        rod((x,0,.361),(x+.082,-.13,.45),.05,13)
        pot(x,0,h-.033,[(0,.041),(.067,.086)],9 if j%2 else 8,6)
        pot(x,0,h+.033,[(0,.038),(.029,.023)],15,6)


def sconce():
    box(0,.195,.386,.181,.083,.428,1)
    box(0,.032,.597,.073,.422,.071,6)
    rod((0,.174,.347),(0,-.101,.598),.031,6)
    pot(0,-.083,0,[(0,.065),(.068,.211)],5,6)
    pot(0,-.083,.068,[(0,.144),(.341,.167)],15,6)
    pot(0,-.083,.409,[(0,.216),(.126,.064)],6,6)
    rod((0,-.083,.507),(0,-.083,.589),.038,5)
    for i in sides:
        for j in sides:
            box(i*.147,-.083+j*.103,.234,.033,.031,.388,5)


def scraper():
    box(0,0,.052,.66,.488,.104,6)
    for i in sides:
        box(i*.263,.148,.268,.062,.062,.536,1)
        box(i*.197,-.068,.161,.066,.062,.138,5)
    box(0,-.068,.224,.464,.044,.065,7)
    for j in range(6):
        box((j-2.5)*.066,.071,.132,.045,.121,.064,2)
    loft([[(x,y,z+h) for x,y,z in [(-.357,-.191,.426),(.357,-.191,.426),(.357,.216,.531),(-.357,.216,.531)]]
          for h in (0,.05)],17)


items = {
    porch: ("Storm porch","canopy timber",None,(0,0,0,0)),
    entry: ("Paneled door","oak entrance", (1.085,2.098,.089),(-2,.612,0,0)),
    glazed: ("Garden door","glass panes",(1.085,2.098,.089),(2,.612,0,0)),
    flowers: ("Flower box","window garden", (1.18,.31,.35),(-2,-.512,0,0)),
    sconce: ("Wall lantern","sconce bracket",None,(-.804,-.759,1.183,0)),
    scraper: ("Boot scraper","mud brush",(.651,.49,.44),(1.454,-.537,0,0)),
}
proxies={"porch":[proxy(i*.802,1.13,.456,.171,2.26,.156) for i in sides] +
         [proxy(0,2.572,0,1.921,.769,1.283)]}
route=[(0,1.67),(0,-1.29)]
