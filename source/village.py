"""Original Cozy additions. Coordinates are X, depth, height in metres."""
from math import sin, cos, pi
from source.mesh import box, pot, rod, palette, face, loft

palette.extend("453135 704233 a96643 dc9b57 ffe5b2 386161 76a39a b8d6bc 993740 db5242 f59f31 394250 315e46 579251 99bb53 e8da74".split())


def door():
    for i in range(6):
        box((i-2.5)*.21, 0, 1.05, .209, .075, 2.1, 21 if i%2 else 22)
    for h in (.14, 1.96):
        box(0,-.06,h,1.26,.045,.18,17)
    for s in (-1,1):
        rod((0,.038*s,1.46),(0,.062*s,1.46),.325,19,10)
        rod((0,.062*s,1.46),(0,.067*s,1.46),.266,21,16)
        box(0,.076*s,1.46,.373,.02,.217,20)
        rod((0,.085*s,1.46),(0,.11*s,1.46),.053,25,10)
        rod((.49,.034*s,.93),(.49,.13*s,.93),.071,26,10)


def rail(gated):
    for h in (.32,.85):
        box(0,.045,h,1.96 if gated else 2,.09,.118,17)
    for i in range(-4,5):
        h = 1.06 + (.22*cos(i*pi/8) if gated else 0)
        box(i*.22,-.04,h/2,.162,.08,h,22 if gated else 20)
        pot(i*.22,-.04,h,[(0,.09),(.1,.022)],19,8)
    if gated:
        rod((-.89,.134,.32),(.89,.134,.85),.065,18)
        box(.83,-.105,.85,.21,.05,.092,26)


def gate():
    rail(True)


def fence():
    rail(False)


def path():
    box(0,0,.026,2,2,.052,18)
    for i in range(3):
        for j in range(3):
            box((i-1)*2/3,(j-1)*2/3,.066,.65,.65,.028,19 if (i+2*j)%4 else 4)


def grass():
    for i in range(9):
        x,y = .14*cos(i*2.4),.14*sin(i*2.4)
        rings = []
        height = .19+.059*(i%4)
        for bend,z,radius in [(1,.015,.042),(1.18,.56*height,.032),(1.7,height,.005)]:
            rings.append([(x*bend+radius*cos(j*2*pi/5),y*bend+radius*sin(j*2*pi/5),z)
                          for j in range(5)])
        loft(rings,28+i%3)
    pot(0,0,0,[(0,.205),(.058,.176)],29)


def parcel():
    box(0,0,.176,.553,.415,.352,19)
    box(0,0,.179,.048,.423,.358,24)
    box(0,0,.178,.56,.046,.356,24)
    box(.14,-.112,.355,.163,.097,.006,20)
    pot(0,0,.358,[(0,.064),(.031,.047)],25)


def basket():
    pot(0,0,0,[(0,.233),(.31,.34),(.32,.303),(.061,.211)],19,10)
    for h,r in [(.087,.268),(.222,.316),(.297,.341)]:
        # Close each narrow hoop on itself so no cap spans the basket opening.
        profile = [(0,r),(.021,r+.006),(.022,r-.013),(0,r-.018)]
        for i in range(10):
            def point(j, pair):
                z,radius = pair
                return (radius*cos(j*pi/5),radius*sin(j*pi/5),h+z)
            for j in range(4):
                a,b = profile[j-1],profile[j]
                face([point(i,a),point(i+1,a),point(i+1,b),point(i,b)],18)
    arc = [(.319*cos(i*pi/8),0,.307+.352*sin(i*pi/8)) for i in range(9)]
    for a,b in zip(arc,arc[1:]):
        rod(a,b,.03,17,5)


def crate():
    for i in range(4):
        box(0,0,.097+i*.195,.924,.82,.19,18+i%2)
    for s in (-1,1):
        for t in (-1,1):
            box(s*.46,t*.41,.4,.092,.092,.8,17)
        rod((-.43,s*.425,.053),(.43,s*.425,.739),.063,17)


def barrel():
    pot(0,0,0,[(0,.362),(.5,.435),(1,.362)],18,14)
    for h,r in [(.091,.393),(.46,.442),(.85,.396)]:
        pot(0,0,h,[(0,r),(.061,r)],27,14)
    pot(.18,0,1,[(0,.064),(.025,.057)],17)


def storage():
    box(0,0,.058,1.3,.78,.116,17)
    for s in (-1,1):
        box(0,s*.35,.408,1.3,.08,.584,22)
        box(s*.61,0,.408,.08,.62,.584,21)
        box(s*.501,-.404,.407,.071,.028,.58,19)
    box(0,-.417,.553,.145,.056,.218,26)


def loaf():
    rod((-.24,0,.13101),(.24,0,.13101),.1418,19,8)
    for x in (-.13,0,.13):
        rod((x-.033,-.091,.231),(x+.033,.091,.231),.042,20,6)


def oven():
    box(0,0,.448,1.59,1.29,.896,17)
    box(0,0,.943,1.72,1.44,.094,19)
    pot(0,0,.99,[(0,.7),(.311,.684),(.565,.471),(.66,.263)],25,16)
    box(0,.21,1.888,.342,.342,.748,18)
    box(0,.21,2.29,.436,.436,.056,17)
    rod((0,-.493,1.248),(0,-.71,1.248),.255,16,12)
    for i in range(9):
        a = i*pi/8
        rod((.314*cos(a),-.455,1.248+.314*sin(a)),
            (.314*cos(a),-.714,1.248+.314*sin(a)),.067,20,8)
    box(0,-.723,1.12,.301,.026,.045,26)


def plaque():
    box(0,0,.245,1.85,.088,.49,17)
    box(0,-.05,.245,1.73,.012,.388,21)
    for s in (-1,1):
        rod((s*.8,-.055,.245),(s*.8,-.075,.245),.036,26,8)


def chimney():
    for i in range(9):
        box(0,0,.106+i*.212,.46,.45,.212,24 if i%3 else 18)
    for z in (1.42,1.9):
        box(0,0,z,.58,.57,.105,19)
    for x in (-.138,.138):
        pot(x,0,1.95,[(0,.103),(.21,.089),(.24,.113),(.3,.113),(.3,.076),(.155,.074)],17,10)


def shade():
    for s in (-1,1):
        rod((s*1.04,0,.035),(s*1.04,-.843,.32),.043,17)
    for i in range(-4,5):
        x = i*.26
        col = 22 if i%2 else 20
        rod((x,0,.592),(x,-.9,.293),.14,col,10)
        box(x,-.883,.128,.258,.063,.256,col)
    box(0,0,.519,2.38,.115,.148,17)


recipes = {
    chimney: "Twin pot chimney", shade: "Striped shop sunshade",
    door: "Envelope front door", gate: "Garden swing gate", fence: "Cream picket fence",
    path: "Honey stone paving", grass: "Meadow grass tuft", parcel: "Ribbon parcel",
    basket: "Harvest basket", crate: "Braced crate", barrel: "Hooped barrel",
    storage: "Mint storage chest", loaf: "Scored bread loaf", oven: "Brick bread oven",
    plaque: "Brass shop plaque",
}



# The component tracer resolves source.<pack>.items by permanent recipe name.
# Place the supplemental pieces on a study grid independent of the furnished demo.
title = "Cozy Village Starter Kit"
theme = ["cozy", "village"]
categories = {"grass":"vegetation", "loaf":"food", "basket":"storage", "barrel":"storage",
              "crate":"storage", "parcel":"equipment", "plaque":"signage", "storage":"furniture",
              "oven":"furniture"}
category = "structure"
sizes = {
    door:(1.26,2.1,.075), gate:(1.96,1.28,.16), fence:(2,1.06,.16),
    barrel:(.85,1,.85), crate:(.924,.8,.82), storage:(1.3,.7,.78),
    oven:(1.59,1.65,1.29),
}
items = {fn:(name, "village "+fn.__name__, sizes.get(fn), ((i%5-2)*3,i//5*3,0,0))
         for i,(fn,name) in enumerate(recipes.items())}
route = [(-7,-2),(7,-2)]
