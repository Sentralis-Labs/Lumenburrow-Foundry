"""Reedbend. Stilt settlement with a shallow bowed span."""
from source.mesh import box, loft, rod, pot, palette
from source.collision import box as proxy

palette.extend("574236 96663e b08345 e2b655 676739 87934f 31615b 478274".split())
title="Reedbend   /   Stilt hamlet"
category="structure"
sides=(-1,1)


def hut():
    for i in sides:
        for j in sides:
            pot(.936*i,.727*j,0,[(0,.104),(2.793,.093)],16,8)
        box(i*.928,0,1.767,.084,1.486,2.104,20)
        box(i*.716,-.729,1.745,.433,.091,2.099,21)
        box(i*.488,-.801,1.754,.079,.103,2.118,16)
        for j in range(3):
            box(i*.698,-.786,1.062+j*.598,.424,.082,.078,17)
    box(0,.692,1.761,1.901,.078,2.069,21)
    box(0,0,.647,2.138,1.763,.146,17)
    box(0,-.754,2.804,1.913,.087,.11,16)
    for k in range(4):
        loft([[(x*w,y*d,2.727+h) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for h,w,d in [(k*.241,1.303-.247*k,1.076-.247*k),
                            (.316+k*.241,.956-.247*k,.729-.222*k)]],18 if k%2 else 19)
    box(0,0,3.752,.686,.189,.221,16)


def offset(y):
    return .306*(1-(y/1.2)**2)


def span():
    for j in range(12):
        a=-1.2+.2*j
        b=a+.196
        loft([[(offset(y)+x,y,z) for x,y in [(-.764,a),(.764,a),(.764,b),(-.764,b)]]
              for z in (.607,.72)],17 if j%2 else 18)
    for i in sides:
        for j in range(5):
            y=(j-2)*.564
            x=.728*i+offset(y)
            pot(x,y,0,[(0,.067),(1.488,.067)],16,6)
            pot(x,y,1.344,[(0,.082),(.063,.082)],22,6)
            if j:
                rod((x,y,1.276),(.728*i+offset(y-.564),y-.564,1.276),.047,16)


def platform():
    for j in range(9):
        box(0,.2*(j-4),.663,2.165,.196,.114,17)
    for i in sides:
        box(i*.724,0,.538,.132,1.8,.139,16)
        for j in sides:
            pot(.986*i,.763*j,0,[(0,.093),(.89,.093)],16,8)
            pot(.986*i,.763*j,.744,[(0,.11),(.063,.11)],19,8)


def stairs():
    for j in range(4):
        y=(j-1.5)*.331
        h=.18*(j+1)
        box(0,y,h-.058,1.477,.325,.116,18)
        for i in sides:
            box(.608*i,y,h/2-.041,.114,.144,h-.082,16)
    for i in sides:
        rod((i*.579,-.562,.072),(i*.579,.587,.639),.085,17)


def ramp():
    loft([[(x,y,h+z) for x,y,z in [(-.744,-1.2,0),(.744,-1.2,0),(.744,1.2,.649),(-.744,1.2,.649)]]
          for h in (0,.071)],17)
    for j in range(12):
        box(0,-1.1+j*.2,.102+.649*j/12,1.488,.048,.041,18)
    for i in sides:
        box(.653*i,1.09,.31,.126,.163,.62,16)
        rod((.697*i,-1.142,.132),(.697*i,1.163,.761),.056,22)


def mast():
    pot(0,0,0,[(0,.128),(.403,.114),(.49,.074),(2.679,.073)],16,8)
    box(.291,0,2.489,.909,.104,.112,17)
    rod((0,0,2.017),(.399,0,2.496),.043,17)
    pot(.593,0,1.797,[(0,.091),(.088,.174),(.456,.149),(.551,.047)],15,8)
    for z in (1.822,2.204):
        pot(.593,0,z,[(0,.174),(.061,.174)],22,8)
    rod((.593,0,2.326),(.593,0,2.482),.024,5)


items={
    hut:("Reed hut","thatched dwelling",None,(-2.217,1.74,0,0)),
    span:("Bowed span","boardwalk curve",None,(0,0,0,0)),
    platform:("Wading platform","landing stilt",None,(0,2.1,0,0)),
    stairs:("Stilt steps","stair approach",None,(-2.217,.194,0,0)),
    ramp:("Dock ramp","gangway incline",None,(0,-2.4,0,0)),
    mast:("Lantern mast","lamp beacon",(.196,2.538,.196),(1.343,1.584,0,148)),
}
proxies={
    "hut":[proxy(0,.639,0,2.132,.162,1.768),proxy(0,1.756,-.698,1.811,2.101,.113),
           proxy(0,3.2,0,2.534,.916,2.099)] +
          [proxy(i*.926,1.737,0,.119,2.034,1.419) for i in sides] +
          [proxy(i*.716,1.721,.729,.472,2.002,.132) for i in sides],
    "span":[proxy(offset(y),.659,-y,1.509,.122,.4) for y in (-1,-.6,-.2,.2,.6,1)] +
           [proxy(offset(y)+i*.728,1.064,-y,.146,.819,.4) for i in sides for y in (-1,-.6,-.2,.2,.6,1)],
    "platform":[proxy(0,.657,0,2.162,.126,1.8)] +
               [proxy(.986*i,.44,.763*j,.193,.88,.193) for i in sides for j in sides],
    "stairs":[proxy(0,.09*(j+1),(1.5-j)*.331,1.477,.18*(j+1),.331) for j in range(4)],
    "ramp":[proxy(0,(.071+.649*(j+1)/16)/2,1.125-.15*j,1.488,.071+.649*(j+1)/16,.15)
            for j in range(16)],
}
route=[(.157,1.14),(.157,-2.79)]
route_height=1.634
