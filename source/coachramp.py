from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("13191f 25323b 394450 4e5e6b 657b8b 8b9eaa b5c4c5 d3d9ce 125252 0c7875 1aaba2 66cbbf c77827 e6a132 f9c247 fde4a8".split())
category="structure"
theme=["transit","bus","boarding"]


def deck():
    box(0,0,.058,3,3,.116,18)
    box(0,0,.145,3,3,.07,20)


title="Vehicle Bridging Plates"


def landing():
    for x in (-1.163,1.163):
        box(x,0,.09,.674,3,.18,20)
    for s in (-1,1):
        box(0,s*.858,.134,1.749,.123,.201,30)


def cassette():
    landing()
    box(0,0,.118,1.697,1.616,.124,22)
    for s in (-1,1):
        box(-.531,s*.909,.184,.798,.283,.332,24)
        rod((-.542,s*.932,.218),(.876,s*.932,.218),.068,21,8)
        box(.878,s*.931,.238,.139,.166,.266,28)
    for i in range(6):
        box(-.686+i*.274,0,.184,.052,1.493,.016,18)


def folding():
    landing()
    for x in (-.419,.419):
        box(x,0,.122,.827,1.632,.116,21)
        for y in (-.721,.721):
            box(x,y,.183,.702,.103,.023,29)
    rod((0,-.938,.126),(0,.938,.126),.069,17,8)
    for y in (-.933,.933):
        box(0,y,.369,.166,.158,.406,17)
        rod((0,y,.533),(.726,y,.867),.051,22)
        box(.715,y,.869,.194,.133,.103,27)


def telescopic():
    landing()
    box(0,0,.074,1.701,1.627,.086,18)
    for s in (-1,1):
        box(0,s*.485,.14,1.712,.425,.08,22)
        for i in range(3):
            box(-.553+i*.553,s*.842,.256-.033*i,.582,.201,.287-.052*i,24+i)
        box(.713,s*.848,.297,.144,.201,.047,30)
    box(0,0,.136,1.714,.556,.088,19)


def lift():
    landing()
    box(0,0,.113,1.706,1.636,.134,19)
    for s in (-1,1):
        y=s*.939
        for x in (-.786,.786):
            box(x,y,.693,.176,.186,1.162,25)
            box(x,y,1.261,.197,.207,.109,30)
            rod((x,y,.237),(-x,y,1.088),.061,22)
        box(0,y,1.073,1.657,.123,.13,17)
        rod((0,y-.139,.677),(0,y+.14,.677),.114,30,8)


def cart():
    deck()
    for x in (-.727,.727):
        rod((x,.838,.331),(x,1.342,.331),.156,17,10)
    box(0,1.086,.498,1.874,.648,.148,25)
    for y in (.954,1.211):
        box(0,y,1.372,1.507,.13,1.625,21)
        for x in (-.713,.713):
            box(x,y,1.373,.096,.167,1.63,30)
    for x in (-.81,.81):
        box(x,1.091,.799,.117,.621,.589,24)
    box(0,.814,1.028,1.636,.099,.155,17)


def roller():
    deck()
    box(0,1.108,.271,2.381,.681,.183,24)
    for x in (-.957,.957):
        box(x,1.111,.586,.148,.608,.621,18)
    for y in (.991,1.258):
        rod((-1.093,y,.836),(1.093,y,.836),.121,22,10)
    rod((1.059,1.113,.846),(1.221,1.113,1.391),.057,30)
    box(1.212,1.112,1.393,.117,.444,.145,17)


def hitch():
    deck()
    pot(0,1.106,.167,[(0,.322),(.139,.299),(.183,.132),(.862,.124)],24,8)
    box(0,1.109,1.081,1.653,.227,.179,19)
    for x in (-.711,.711):
        box(x,1.026,.884,.172,.136,.487,30)
        box(x,.922,.666,.175,.329,.123,30)
    rod((0,1.108,1.118),(.396,1.108,1.689),.066,21)
    box(.399,1.108,1.678,.262,.156,.123,26)


def rack():
    deck()
    for x in (-1.048,1.048):
        box(x,1.117,.977,.119,.644,1.608,24)
    for i in range(5):
        z=.29+i*.323
        box(0,1.12,z,2.181,.664,.093,17)
        if i!=3:
            box(0,1.091,z+.112,1.945,.633,.137,22)
            box(-.58,.784,z+.113,.634,.062,.103,30)
    box(0,1.11,1.791,2.37,.699,.108,25)


items={
    cart:("Bridge panel cart","stowed",None,(-4.5,1.5,0,0)),
    roller:("Plate feed rollers","crank",None,(-1.5,1.5,0,0)),
    hitch:("Ramp hitch cradle","hooks",None,(1.5,1.5,0,0)),
    rack:("Spare bridge rack","slots",None,(4.5,1.5,0,0)),
    cassette:("Cassette bridge","piston",None,(-4.5,-1.5,0,0)),
    folding:("Hinged boarding span","arms",None,(-1.5,-1.5,0,0)),
    telescopic:("Telescopic bridge","tracks",None,(1.5,-1.5,0,0)),
    lift:("Railed access lift","braces",None,(4.5,-1.5,0,0)),
}
proxies={}
for fn in items:
    p=proxies[fn.__name__]=[proxy(0,.09,0,3,.18,3)]
    if fn in (cart,roller,hitch,rack):
        w,h={cart:(1.855,1.966),roller:(2.379,.771),hitch:(1.611,1.177),rack:(2.266,1.649)}[fn]
        p.append(proxy(0,.18+h/2,-1.094,w,h,.639))
    else:
        h={cassette:.181,folding:.549,telescopic:.219,lift:1.077}[fn]
        for s in (-1,1):
            p.append(proxy(0,.18+h/2,s*.909,1.751,h,.225))
route=[(-5.921,1.5),(5.921,1.5)]
route_height=1.118
