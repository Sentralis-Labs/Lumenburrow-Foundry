"""Shellstead. A traveling settlement carried by a giant tortoise."""
title="Shellstead   /   The long walk"
from source.mesh import loft,pot,box,rod,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("263738 456051 6f8652 9eab62 d3c37b 543533 744834 9c673e c58b4c f0bb60 f8dc91 964341 d76e4c 1a605b 2b9280 ffeab6".split())
category="structure"
theme=["fantasy","travel"]
landing=3.473


def pilgrim():
    # Long axis X with the face toward negative X.
    for s in [-1,1]:
        for t in [-1,1]:
            x=1.787*s
            y=1.257*t
            loft([[(x+shift+.581*r*cos(j*pi/4),y+.526*r*sin(j*pi/4),z) for j in range(8)] for r,z,shift in [(.898,0,.15*s),(1.088,.282,.136*s),(.876,.924,0),(1.163,1.746,-.434*s)]],18)
            for j in [-1,0,1]:
                pot(x+s*(.594-.079*abs(j)),y+j*.276,.011,[(0,.148),(.177,.117),(.244,.044)],20,4)
            rod((x,y+t*.396,.599),(x,y+t*.493,.601),.197,17,6)
    loft([[(3.008*r*cos(i*pi/8),2.307*r*sin(i*pi/8),z) for i in range(16)] for r,z in [(.658,.714),(.946,1.293),(1,1.744),(.886,2.39),(.567,3.109),(.285,3.249)]],21)
    for j in range(12):
        a=pi*j/6
        def edge(rad,w,h):
            return [(3.071*rad*cos(a+u),2.346*rad*sin(a+u),h) for u in [-w,w]]
        loft([edge(r-.161,.231,h)[::-1]+edge(r,.248,h) for r,h in [(1,1.417),(1.032,1.783),(.924,2.345),(.692,2.968)]],22+j%3)
    loft([[(x,y+r*.92*cos(i*pi/4),z+r*sin(i*pi/4)) for i in range(8)] for x,y,z,r in [(-4.372,-.271,1.814,.241),(-4.113,-.239,1.967,.532),(-3.627,-.181,1.984,.636),(-3.293,-.081,1.822,.472),(-2.884,0,1.398,.387),(-2.245,0,1.438,.645)]],18)
    for s in [-1,1]:
        y=-.212+s*.477
        rod((-3.942,y-.112*s,2.134),(-3.942,y+.093*s,2.134),.181,20,8)
        rod((-3.99,y+.07*s,2.124),(-3.99,y+.131*s,2.124),.119,16,8)
        rod((-4.038,y+.119*s,2.159),(-4.038,y+.143*s,2.159),.039,31,5)
        rod((-4.315,-.242+.258*s,1.77),(-3.948,-.211+.475*s,1.741),.034,16)
    loft([[(x,.76*r*cos(i*pi/4),z+r*sin(i*pi/4)) for i in range(8)] for x,z,r in [(2.421,1.34,.318),(3.179,1.134,.173),(3.561,.842,.028)]],17)

def saddle():
    for s in [-1,1]:
        x=1.177*s
        box(x,0,1.61,.196,3.771,.179,21)
        for t in [-1,1]:
            rod((x,1.679*t,1.639),(x,2.282*t,.126),.124,27)
            box(x,2.269*t,.112,.391,.239,.224,25)
            rod((x,1.536*t,1.609),(x,.813*t,.983),.163,22)
        box(0,1.702*s,1.752,4.671,.178,.207,23)
    for i in range(15):
        box(.31*(i-7),0,1.824,.303,3.651,.151,23+i%2)


def tent():
    for s in [-1,1]:
        for t in [-1,1]:
            box(.656*s,.702*t,.896,.102,.102,1.792,21)
        box(.647*s,0,.806,.079,1.379,1.601,29)
        box(.489*s,-.707,.751,.264,.062,1.479,30)
        box(.663*s,0,1.611,.153,1.55,.161,25)
    box(0,.697,.826,1.307,.102,1.643,30)
    loft([[(s*w,t*d,z) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]] for w,d,z in [(.818,.892,1.62),(.826,.899,1.742),(.217,.322,2.328),(.094,.159,2.418)]],27)
    for i in range(9):
        x=.178*(i-4)
        box(x,-.891,1.601,.174,.077,.196,25 if i%2 else 28)
    pot(0,0,2.381,[(0,.127),(.266,.04)],25,8)


def lookout():
    for s in [-1,1]:
        for t in [-1,1]:
            box(.544*s,.496*t,.866,.099,.102,1.732,21)
        for z in [.344,.806]:
            box(.552*s,0,z,.088,1.086,.123,23)
            box(0,.497*s,z,1.121,.093,.114,22)
        rod((s*.54,.489,1.25),(0,.489,1.72),.078,22)
    box(0,0,1.771,1.317,1.251,.117,21)
    for j in range(7):
        box((j-3)*.19,0,1.868,.188,1.316,.147,29+j%2)
    rod((0,0,1.866),(0,0,2.992),.048,21,6)
    box(.379,0,2.727,.743,.051,.392,27)
    box(.185,0,2.732,.088,.069,.397,25)


def baluster():
    for s in [-1,1]:
        box(s*.773,0,.471,.126,.146,.942,21)
        pot(s*.773,0,.921,[(0,.116),(.123,.08)],25,6)
    for z in [.197,.836]:
        box(0,0,z,1.547,.084,.093,24)
    for i in range(5):
        x=(i-2)*.271
        rod((x-.131,0,.207),(x+.144,0,.832),.043,29)
        rod((x+.131,0,.207),(x-.144,0,.832),.043,30)


def steps():
    for s in [-1,1]:
        rod((.441*s,-.172,.041),(.441*s,.118,3.531),.051,23,6)
        pot(.441*s,-.172,0,[(0,.076),(.137,.076)],21,6)
        rod((.441*s,.116,3.417),(.441*s,.873,3.417),.081,21)
    for i in range(11):
        box(0,-.147+i*.026,.277+i*.303,.967,.164,.083,24)

items={
    pilgrim:("Old pilgrim","giant tortoise",None,(0,0,0,0)),
    saddle:("Saddle deck","strap platform",None,(0,0,landing-1.8995,0)),
    tent:("Folded canopy","saddle tent",(1.336,1.819,1.446),(1.368,.542,landing,0)),
    lookout:("Pennant shelter","lookout post",(1.126,1.831,1.064),(-1.488,.792,landing,0)),
    baluster:("Woven guard","deck rail",(1.601,.973,.129),[(1.427,-1.686,landing,0),(-1.427,-1.686,landing,0)]),
    steps:("Trail ladder","boarding rungs",None,(0,-2.547,0,0)),
}
proxies={
    "pilgrim":[proxy(0,1.753,0,5.344,1.952,4.104),proxy(-3.535,1.837,.184,1.542,1.103,1.038)]+[proxy(s*1.846,.411,t*1.257,.957,.822,.894) for s in [-1,1] for t in [-1,1]],
    "saddle":[proxy(0,1.7895,0,4.639,.22,3.631)],
}
route_height=landing+.913
route=[(0,1.618),(0,-1.61)]
