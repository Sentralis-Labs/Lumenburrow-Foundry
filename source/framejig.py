"""Furniture Frame Clamping and Squaring Benches. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("181e21 242e33 455057 666e74 979fa2 cad2cb eddfc2 fff4d3 16382b 275442 50715a 962c20 c5412e 694936 996b48 c5996b".split())
theme = ["woodworking","repair","craft"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Furniture Frame Clamping and Squaring Benches"


def table():
    box(0,0,.853,1.6,.944,.114,30)
    for s in sides:
        for t in sides:
            box(.661*s,.342*t,.406,.134,.161,.812,29)
        box(.661*s,0,.211,.102,.76,.127,30)
    box(0,0,.209,1.356,.121,.093,29)

def pegs():
    table()
    for i in range(7):
        pot((i-3)*.19,.374,.896,[(0,.049),(.327,.044),(.351,.027)],31,6)
    box(0,-.413,.604,1.256,.109,.187,25)


def rack():
    table()
    for s in sides:
        box(s*.611,.381,1.34,.092,.104,.891,24)
    for z in (1.291,1.679):
        box(0,.381,z,1.339,.153,.069,26)
        for i in range(5):
            x=(i-2)*.217
            rod((x,.362,z),(x,.251,z-.214),.049,21)
            box(x,.251,z-.213,.083,.086,.13,28)


def cabinet():
    table()
    box(0,0,.469,1.156,.684,.641,24)
    for s in sides:
        box(.28*s,-.361,.473,.54,.052,.581,25)
        box(s*.077,-.391,.595,.041,.043,.162,21)


def tray():
    table()
    for i in range(3):
        box(0,0,.298+i*.156,1.378,.681,.043,31)
        for s in sides:
            box(s*.569,0,.347+i*.156,.111,.662,.127,29)


def corner():
    box(0,0,.047,.811,.568,.094,25)
    box(-.343,0,.163,.076,.566,.143,20)
    box(0,.233,.152,.738,.084,.123,20)
    rod((-.187,.081,.134),(.258,-.249,.134),.064,21)
    box(.061,-.104,.145,.207,.228,.201,24)
    rod((.178,-.193,.134),(.336,-.309,.134),.079,28,6)


def strap():
    box(0,0,.038,1.022,.511,.076,29)
    for s in sides:
        box(s*.405,0,.178,.157,.46,.212,31)
        box(0,s*.212,.185,.907,.029,.064,16)
    rod((-.441,0,.177),(.553,0,.177),.031,20,6)
    rod((.554,-.114,.177),(.554,.114,.177),.045,28,6)


def square():
    box(0,0,.048,.917,.221,.096,24)
    box(-.319,0,.389,.104,.113,.681,21)
    for i in range(7):
        box(-.297,-.059,.177+i*.075,.064,.013,.014,16)
    box(0,0,.249,.828,.138,.059,20)
    box(.172,0,.189,.08,.114,.271,28)


def cross():
    for s in sides:
        box(s*.494,0,.311,.094,.218,.622,30)
        rod((s*.491,0,.061),(-s*.491,0,.573),.056,21)
        box(0,0,.319+s*.249,.994,.191,.093,31)
    rod((0,-.138,.319),(0,.124,.319),.092,25,8)

items = {
    pegs: ("Peg stop trestle","workbench",(1.6,.91,.944),(-2.4,1.280,0,0)),
    rack: ("Clamp storage backboard","repair station",(1.6,.91,.944),(-0.8,1.280,0,0)),
    cabinet: ("Enclosed tool bench","frame bench",(1.6,.91,.944),(0.8,1.280,0,0)),
    tray: ("Sliding caul shelves","caul storage",(1.6,.91,.944),(2.4,1.280,0,0)),
    corner: ("Miter jaw block","corner clamp",(.81,.254,.568),(-2.4,1.213,0.91,0)),
    strap: ("Tensioned frame strap","belt vise",(1.02,.284,.511),(-0.8,1.183,0.91,0)),
    square: ("Upright offset square","layout rule",(.917,.728,.221),(0.8,1.280,0.91,0)),
    cross: ("Diagonal squaring brace","cross tension",(1.083,.622,.218),(2.4,1.280,0.91,0)),
}
route = [(-2.8,0),(2.8,0)]
proxies = {
    "rack":[proxy(0,.455,0,1.6,.91,.944),proxy(0,1.346,-.349,1.339,.87,.232)],
    "pegs":[proxy(0,.455,0,1.6,.91,.944),proxy(0,1.078,-.374,1.238,.335,.094)]
}
