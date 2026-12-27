"""Institutional Steamers and Tilting Kettles. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("181f21 242e33 455057 666e74 979fa2 cad2cb ededdf fff4d3 16382b 276353 428c84 85a991 963f20 b86d2a e5a336 ffd871".split())
theme = ["commercial","kitchen","catering"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Institutional Steamers and Tilting Kettles"


def plinth():
    box(0,0,.069,1.481,.854,.138,17)
    box(0,0,.506,1.581,.948,.748,20)
    box(0,0,.894,1.6,.995,.052,21)


def dial(x,z):
    rod((x,-.456,z),(x,-.503,z),.081,17,10)
    rod((x,-.496,z),(x,-.521,z),.057,29,8)
    box(x,-.525,z+.021,.017,.016,.059,23)

def sump():
    plinth()
    for i in range(9):
        box((i-4)*.156,-.478,.457,.064,.035,.421,17)
    dial(.57,.763)


def cupboards():
    plinth()
    for s in sides:
        box(s*.373,-.477,.509,.728,.023,.669,25)
        box(s*.097,-.503,.512,.047,.047,.292,21)


def purge():
    plinth()
    box(0,-.481,.572,1.466,.042,.426,24)
    for i in range(4):
        x=(i-1.5)*.34
        box(x,-.51,.57,.211,.033,.286,22)
        for j in range(3):
            box(x,-.531,.498+j*.068,.152,.019,.034,17)


def supply():
    plinth()
    for x in (-.547,0,.547):
        dial(x,.678)
        box(x,-.488,.366,.391,.056,.184,26)
        rod((x,-.497,.362),(x,-.551,.362),.055,19,6)


def jacket():
    for s in sides:
        box(s*.486,0,.283,.146,.507,.566,19)
        rod((s*.489,0,.476),(s*.294,0,.476),.087,21,8)
    pot(0,0,.079,[(0,.121),(.184,.328),(.477,.391),(.525,.401)],21,12)
    pot(0,0,.591,[(0,.413),(.062,.406),(.134,.091),(.204,.074)],22,12)
    rod((.481,0,.449),(.558,-.316,.727),.049,17)
    rod((.543,-.259,.673),(.579,-.379,.784),.057,30,6)


def steamer():
    box(0,0,.511,1.208,.828,1.022,19)
    for i in range(3):
        z=.177+i*.334
        box(-.071,-.422,z,1.012,.077,.289,22)
        box(-.065,-.468,z,.659,.066,.046,17)
        rod((.524,-.403,z),(.524,-.459,z),.049,30,8)
    box(0,0,1.038,1.28,.873,.072,20)
    pot(.378,.19,1.051,[(0,.087),(.189,.087),(.214,.113)],18,8)


def well():
    box(0,0,.157,1.433,.883,.314,22)
    for i in range(3):
        x=(i-1)*.451
        box(x,0,.332,.426,.809,.054,20)
        box(x,0,.361,.353,.725,.032,21)
        box(x,0,.397,.048,.224,.065,17)


def lance():
    box(0,0,.067,1.233,.371,.134,25)
    for s in sides:
        box(s*.522,0,.406,.082,.159,.766,19)
    rod((-.59,0,.772),(.59,0,.772),.082,21,8)
    for i in range(3):
        x=(i-1)*.345
        rod((x,0,.772),(x,-.27,.772),.049,18,8)
        rod((x,-.25,.772),(x,-.25,.354),.035,21,6)
        pot(x,-.251,.536,[(0,.061),(.081,.061)],30,8)

items = {
    sump: ("Vented condensate base","steam cabinet",(1.6,.92,.995),(-2.4,1.280,0,0)),
    cupboards: ("Steam service cupboard","access doors",(1.6,.92,.995),(-0.8,1.280,0,0)),
    purge: ("Filter bank cabinet","steam vent",(1.6,.92,.995),(0.8,1.280,0,0)),
    supply: ("Regulator base","steam controls",(1.6,.92,.995),(2.4,1.280,0,0)),
    jacket: ("Tilting jacket kettle","steam vessel",(1.119,.754,.788),(-2.4,1.280,0.92,0)),
    steamer: ("Tiered tray steamer","steam oven",(1.22,1.09,.882),(-0.8,1.280,0.92,0)),
    well: ("Covered hot well","warming pans",(1.433,.408,.883),(0.8,1.280,0.92,0)),
    lance: ("Steam lance manifold","steam nozzles",(1.233,.843,.371),(2.4,1.280,0.92,0)),
}
route = [(-2.8,0),(2.8,0)]
