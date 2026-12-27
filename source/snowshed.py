"""Open-sided avalanche gallery for a 1.2 m high mountain path."""
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("323848 475464 667589 8aa4b5 b6cee1 d3e8ed f8f4e8 523630 885036 a7704b c49761 f1af3d e78a25 975343 345565 203442".split())
sides = (-1,1)
theme = ["medieval","winter","mountain"]

title = "Open Avalanche Gallery and Snow Deflectors"


def footway():
    box(0,0,.49,3,2.89,.98,16)
    for i in range(5):
        x = (i-2)*.6
        box(x,0,1.086,.599,3,.212,18+i%2)
        for s in sides:
            box(x,s*.841,1.195,.313,.074,.01,27)
    for y in (-1.217,1.217):
        box(0,y,1.167,3,.544,.066,17)
    for i in range(3):
        for j in range(6):
            box((j-2.5)*.5,-1.429,.163+i*.326,.492,.141,.321,17+(i+j)%2)
    box(0,0,1.183,3,1.569,.034,20)


def piers():
    for x in (-1.185,1.185):
        box(x,0,.235,.396,.412,.47,17)
        box(x,0,1.302,.24,.251,1.89,23)
        for z,c in [(.504,18),(.949,27),(1.98,17)]:
            box(x,0,z,.289,.31,.122,c)
        rod((x,0,1.637),(x*.439,0,2.299),.124,25)
    box(0,0,2.285,3,.319,.23,24)


def breast():
    box(0,0,1.163,3,.276,2.326,16)
    for i in range(6):
        for j in range(3):
            box((j-1),-.122,.194+i*.387,.992,.131,.374,17+(i+j)%2)
    for x in (-1.248,1.248):
        box(x,-.177,1.248,.212,.236,2.496,23)
    box(0,0,2.355,3,.273,.261,23)
    box(0,0,2.617,3,.356,.366,24)


def shed():
    for i in range(12):
        x = (i-5.5)*.25
        loft([[(u,y,h) for y,h in [(-1.66,.072),(1.66,.736),(1.66,.857),(-1.66,.193)]]
              for u in (x-.125,x+.125)],24+i%2)
    for s in sides:
        box(0,s*1.201,.391+s*.2,3,.24,.382,23)
    loft([[(x,y,h) for y,h in [(-1.684,.178),(1.684,.851),(1.684,1.037),(-1.684,.364)]]
          for x in (-1.5,1.5)],22)


def teeth():
    box(0,0,.102,3,.182,.204,16)
    for i in range(8):
        x = (i-3.5)*.371
        loft([[(x+u,y,z) for y,z in [(-.112,.038),(.089,.038),(.081,.451),(-.112,.21)]]
              for u in (-.041,.041)],18)
        box(x,-.11,.126,.091,.045,.107,27)


def apron():
    for i in range(5):
        x = (i-2)*.364
        box(x,0,.079,.359,.386,.158,17)
        box(x,0,.215,.354,.34,.122,20+i%2)
    box(0,.078,.121,1.81,.14,.155,16)
    for s in sides:
        box(s*.794,0,.337,.138,.183,.57,23)
        box(s*.794,0,.58,.155,.196,.101,27)


def shutter():
    for x in (-.711,.711):
        box(x,0,.774,.138,.187,1.548,23)
    for i in range(6):
        z = .157+i*.249
        loft([[(x,y,z+h) for y,h in [(-.129,-.11),(-.053,-.122),(.132,.114),(.056,.126)]]
              for x in (-.711,.711)],24+i%2)
    for z in (.19,1.469):
        box(0,-.119,z,1.499,.098,.118,23)
    for s in sides:
        rod((s*.712,-.117,1.469),(s*.712,-.21,1.469),.046,27,6)


def fin():
    loft([[(x,y,z) for y,z in [(-.771,0),(.771,0),(.771,1.532),(-.771,.333)]]
          for x in (-.154,.154)],17)
    for s in sides:
        rod((s*.158,-.638,.306),(s*.158,.722,1.354),.082,19)
    box(0,.609,.729,.462,.279,1.458,16)
    box(0,.609,1.478,.529,.394,.087,22)


items = {
    footway: ("Gallery paving and verge","walkway lane",(3,1.2,3),[(x,0,0,0) for x in (-3,0,3)]),
    piers: ("Valley post frame","larch support",None,[(x,-1.201,1.2,0) for x in (-3,0,3)]),
    breast: ("Uphill breast wall","backing slate",(3,2.8,.393),[(x,1.201,1.2,0) for x in (-3,0,3)]),
    shed: ("Raking snow deck","sloped roof",None,[(x,0,3.6,0) for x in (-3,0,3)]),
    teeth: ("Toothed discharge lip","eaves iron",(3,.246,.18),[(x,-1.775,3.689,0) for x in (-3,0,3)]),
    apron: ("Gallery curb and wands","verge paint",(1.81,.298,.333),(0,-1.147,1.2,0)),
    shutter: ("Windward vent shutters","slat screen",(1.499,1.548,.226),(-3,-1.173,1.2,0)),
    fin: ("Stone flow divider","deflector nose",(.342,1.19,1.492),(3,-2.275,0,0)),
}
proxies = {
    "piers": [proxy(s*1.185,1.092,0,.318,2.184,.323) for s in sides]+[proxy(0,2.285,0,3,.23,.319)],
    "shed": [proxy(0,.332,1.2,3,.634,.864),proxy(0,.584,0,3,.353,1.535),proxy(0,.736,-1.2,3,.658,.864)],
}
route = [(-4.121,0),(4.121,0)]
route_height = 2.11
