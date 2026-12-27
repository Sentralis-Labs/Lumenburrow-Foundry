from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("18202a 273340 384451 505e69 667680 8d9ca2 aab8ba d7dede 143660 245790 2a81b6 65b9d0 6f1d2a 9d2934 d54132 f07547".split())
category="structure"
theme=["district","exchanger","station"]


title="Heat Exchanger Stations"


def slab():
    box(0,0,.106,2.529,1.453,.212,18)
    for x in (-.928,.928):
        box(x,0,.426,.276,1.25,.506,19)


def port(y,z,c):
    for s in (-1,1):
        rod((s*.841,y,z),(s*1.382,y,z),.138,21,8)
        rod((s*1.148,y,z),(s*1.281,y,z),.207,c,8)


def plates():
    slab()
    port(-.332,.821,30)
    port(.332,.821,26)
    for x in (-.946,.946):
        box(x,0,1.314,.176,1.376,1.604,17)
    for i in range(13):
        box((i-6)*.137,0,1.311,.112,1.105,1.358,20+i%2)
    for y in (-.593,.593):
        for z in (.733,1.927):
            rod((-1.159,y,z),(1.159,y,z),.065,21,6)


def shell():
    slab()
    port(0,1.21,30)
    rod((-1.046,0,1.21),(1.046,0,1.21),.617,20,12)
    for x in (-.926,.926):
        rod((x-.073,0,1.21),(x+.088,0,1.21),.691,18,12)
        pot(x,0,1.628,[(0,.156),(.433,.151),(.448,.211),(.529,.211)],26,8)


def vertical():
    slab()
    pot(0,0,.179,[(0,.631),(.213,.632),(.304,.531),(2.16,.529),(2.347,.312)],20,12)
    for z,c in ((.821,26),(2.047,30)):
        rod((-1.222,0,z),(1.222,0,z),.174,19,8)
        port(0,z,c)
        pot(0,0,z,[(0,.578),(.093,.581)],17,12)
    pot(0,0,2.471,[(0,.171),(.306,.171)],18,8)


def coil():
    slab()
    for x in (-.932,.932):
        box(x,.284,1.427,.186,.489,1.886,18)
    for i in range(6):
        z=.763+i*.297
        rod((-1.173,-.026,z),(1.173,-.026,z),.117,21,8)
        if i<5:
            pot(1.073*(-1)**i,-.026,z-.052,[(0,.126),(.403,.126)],30 if i<3 else 26,8)


def radiator():
    slab()
    box(0,0,1.251,2.171,.431,1.428,18)
    for i in range(15):
        box((i-7)*.143,-.062,1.274,.065,.731,1.328,21)
    for z,c in ((.712,26),(1.891,30)):
        rod((-1.184,-.402,z),(1.184,-.402,z),.137,c,8)


def bank():
    slab()
    for x in (-.918,.918):
        box(x,0,1.391,.163,1.229,1.761,19)
    for i in range(3):
        for y,c in ((-.331,30),(.331,26)):
            z=.832+i*.553
            rod((-1.14,y,z),(1.14,y,z),.224,20,8)
            rod((.996,y,z),(1.228,y,z),.134,c,8)


def fins():
    slab()
    for x in (-.929,.929):
        box(x,0,.971,.169,1.221,.891,19)
        box(x,0,1.443,.176,1.396,.199,17)
    for y in (-.491,0,.491):
        rod((-1.123,y,1.372),(1.123,y,1.372),.116,30,8)
    for i in range(10):
        box((i-4.5)*.168,0,1.467,.081,1.36,.666,21)
    for x in (-.423,.423):
        pot(x,0,1.757,[(0,.399),(.187,.397)],17,10)
        for j in range(5):
            a=j*tau/5
            rod((x,0,1.953),(x+.337*cos(a),.337*sin(a),1.953),.075,20)


def drum():
    slab()
    box(0,.243,.676,1.649,.55,.998,19)
    rod((0,-.362,1.322),(0,.459,1.322),.982,17,14)
    for i in range(22):
        def p(j):
            a=j*.608
            r=.057+.038*j
            return (r*cos(a),-.422,1.322+r*sin(a))
        rod(p(i),p(i+1),.12,20,8)
    for x,c in ((-.419,26),(.426,30)):
        pot(x,0,1.976,[(0,.15),(.52,.15)],c,8)


items={
    plates:("Clamped plate exchanger","rods",(2.344,2.037,1.311),(-4.5,1.8,0,0)),
    shell:("Horizontal shell unit","barrel",(2.432,1.946,1.273),(-1.5,1.8,0,0)),
    vertical:("Vertical transfer column","cylinder",(1.521,2.341,1.196),(1.5,1.8,0,0)),
    drum:("Spiral transfer drum","coil",(2.177,2.178,1.029),(4.5,1.8,0,0)),
    coil:("Serpentine tube frame","elbows",(2.314,2.125,1.103),(-4.5,-1.8,0,0)),
    radiator:("Finned district radiator","return",(2.247,1.951,1.108),(-1.5,-1.8,0,0)),
    bank:("Stacked exchanger bank","banks",(2.273,2.186,1.235),(1.5,-1.8,0,0)),
    fins:("Twin fan dissipator","cooler",(2.302,1.929,1.269),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
